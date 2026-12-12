
-- =========================================================
-- MANTENISOFT - ORACLE DATABASE 19c
-- Paquete: PKG_MANTENIMIENTOS
-- Objetivo: Gestionar operaciones de mantenimiento.
-- =========================================================

-- ESPECIFICACION DEL PAQUETE
CREATE OR REPLACE PACKAGE pkg_mantenimientos AS

    -- Programar un mantenimiento
    PROCEDURE programar_mantenimiento(
        p_equipo_id IN NUMBER,
        p_fecha_programada IN DATE,
        p_descripcion IN VARCHAR2,
        p_id OUT NUMBER
    );

    -- Completar un mantenimiento
    PROCEDURE completar_mantenimiento(
        p_id IN NUMBER
    );

    -- Obtener un mantenimiento por identificador
    PROCEDURE obtener_mantenimiento(
        p_id IN NUMBER,
        p_resultado OUT SYS_REFCURSOR
    );

    -- Listar todos los mantenimientos
    PROCEDURE listar_mantenimientos(
        p_resultado OUT SYS_REFCURSOR
    );

    -- Listar mantenimientos según su estado
    PROCEDURE listar_por_estado(
        p_estado IN VARCHAR2,
        p_resultado OUT SYS_REFCURSOR
    );

    -- Obtener indicadores del panel
    PROCEDURE obtener_indicadores(
        p_total OUT NUMBER,
        p_pendientes OUT NUMBER,
        p_completados OUT NUMBER,
        p_vencidos OUT NUMBER
    );

    -- Actualizar un mantenimiento
    PROCEDURE actualizar_mantenimiento(
        p_id IN NUMBER,
        p_estado IN VARCHAR2
    );

    -- Consultar mantenimientos de un equipo
    PROCEDURE listar_por_equipo(
        p_equipo_id IN NUMBER,
        p_resultado OUT SYS_REFCURSOR
    );

    -- Consultar mantenimientos mediante paginacion
    PROCEDURE listar_paginado(
        p_numero_pagina IN NUMBER,
        p_tamano_pagina IN NUMBER,
        p_resultado OUT SYS_REFCURSOR
    );

    -- Contar mantenimientos pendientes
    FUNCTION contar_pendientes RETURN NUMBER;

END pkg_mantenimientos;
/

-- CUERPO DEL PAQUETE
CREATE OR REPLACE PACKAGE BODY pkg_mantenimientos AS


    PROCEDURE obtener_mantenimiento(
        p_id IN NUMBER,
        p_resultado OUT SYS_REFCURSOR
    ) IS
    BEGIN
        OPEN p_resultado FOR
            SELECT
                id,
                equipo_id,
                fecha_programada,
                descripcion,
                estado
            FROM mantenimientos
            WHERE id = p_id;
    END obtener_mantenimiento;


    PROCEDURE listar_mantenimientos(
        p_resultado OUT SYS_REFCURSOR
    ) IS
    BEGIN
        OPEN p_resultado FOR
            SELECT
                id,
                equipo_id,
                fecha_programada,
                descripcion,
                estado
            FROM mantenimientos
            ORDER BY fecha_programada, id;
    END listar_mantenimientos;


    PROCEDURE listar_por_estado(
        p_estado IN VARCHAR2,
        p_resultado OUT SYS_REFCURSOR
    ) IS
    BEGIN
        IF p_estado IS NULL OR p_estado NOT IN (
            'Todos',
            'Pendiente',
            'Completado',
            'Vencido'
        ) THEN
            RAISE_APPLICATION_ERROR(
                -20008,
                'El filtro de estado no es valido.'
            );
        END IF;

        OPEN p_resultado FOR
            SELECT
                id,
                equipo_id,
                fecha_programada,
                descripcion,
                estado
            FROM mantenimientos
            WHERE
                p_estado = 'Todos'
                OR (
                    p_estado = 'Pendiente'
                    AND estado = 'Pendiente'
                    AND TRUNC(fecha_programada) >= TRUNC(SYSDATE)
                )
                OR (
                    p_estado = 'Completado'
                    AND estado = 'Completado'
                )
                OR (
                    p_estado = 'Vencido'
                    AND estado = 'Pendiente'
                    AND TRUNC(fecha_programada) < TRUNC(SYSDATE)
                )
            ORDER BY fecha_programada, id;
    END listar_por_estado;


    PROCEDURE obtener_indicadores(
        p_total OUT NUMBER,
        p_pendientes OUT NUMBER,
        p_completados OUT NUMBER,
        p_vencidos OUT NUMBER
    ) IS
    BEGIN
        SELECT
            COUNT(*),
            NVL(SUM(
                CASE WHEN estado = 'Pendiente'
                    THEN 1 ELSE 0 END
            ), 0),
            NVL(SUM(
                CASE WHEN estado = 'Completado'
                    THEN 1 ELSE 0 END
            ), 0),
            NVL(SUM(
                CASE
                    WHEN estado = 'Pendiente'
                     AND TRUNC(fecha_programada) < TRUNC(SYSDATE)
                    THEN 1 ELSE 0
                END
            ), 0)
        INTO
            p_total,
            p_pendientes,
            p_completados,
            p_vencidos
        FROM mantenimientos;
    END obtener_indicadores;


    PROCEDURE actualizar_mantenimiento(
        p_id IN NUMBER,
        p_estado IN VARCHAR2
    ) IS
        v_estado_actual VARCHAR2(20);
    BEGIN
        IF p_estado IS NULL
           OR p_estado NOT IN ('Pendiente', 'Completado') THEN
            RAISE_APPLICATION_ERROR(
                -20009,
                'El estado del mantenimiento no es valido.'
            );
        END IF;

        BEGIN
            SELECT estado
            INTO v_estado_actual
            FROM mantenimientos
            WHERE id = p_id
            FOR UPDATE;
        EXCEPTION
            WHEN NO_DATA_FOUND THEN
                RAISE_APPLICATION_ERROR(
                    -20010,
                    'El mantenimiento solicitado no existe.'
                );
        END;

        UPDATE mantenimientos
        SET estado = p_estado
        WHERE id = p_id;

        IF v_estado_actual <> 'Completado'
           AND p_estado = 'Completado' THEN

            pr_registrar_auditoria(
                p_mantenimiento_id => p_id,
                p_accion => 'COMPLETAR',
                p_observacion =>
                    'Mantenimiento marcado como completado.'
            );
        END IF;

    END actualizar_mantenimiento;

    PROCEDURE programar_mantenimiento(
        p_equipo_id IN NUMBER,
        p_fecha_programada IN DATE,
        p_descripcion IN VARCHAR2,
        p_id OUT NUMBER
    ) IS
    BEGIN
        INSERT INTO mantenimientos (
            id,
            equipo_id,
            fecha_programada,
            descripcion,
            estado
        ) VALUES (
            seq_mantenimientos.NEXTVAL,
            p_equipo_id,
            p_fecha_programada,
            TRIM(p_descripcion),
            'Pendiente'
        )
        RETURNING id INTO p_id;

    EXCEPTION
        WHEN OTHERS THEN
            IF SQLCODE = -2291 THEN
                RAISE_APPLICATION_ERROR(
                    -20004,
                    'El equipo asociado no existe.'
                );
            ELSE
                RAISE;
            END IF;
    END programar_mantenimiento;



    PROCEDURE completar_mantenimiento(
        p_id IN NUMBER
    ) IS
    BEGIN
        UPDATE mantenimientos
        SET estado = 'Completado'
        WHERE id = p_id
          AND estado = 'Pendiente';

        IF SQL%ROWCOUNT = 0 THEN
            RAISE_APPLICATION_ERROR(
                -20005,
                'El mantenimiento no existe o ya fue completado.'
            );
        END IF;

        -- Registrar automaticamente la auditoria
        pr_registrar_auditoria(
            p_mantenimiento_id => p_id,
            p_accion => 'COMPLETAR',
            p_observacion => 'Mantenimiento marcado como completado.'
        );

    END completar_mantenimiento;



    PROCEDURE listar_por_equipo(
        p_equipo_id IN NUMBER,
        p_resultado OUT SYS_REFCURSOR
    ) IS
    BEGIN
        OPEN p_resultado FOR
            SELECT
                id,
                equipo_id,
                fecha_programada,
                descripcion,
                estado
            FROM mantenimientos
            WHERE equipo_id = p_equipo_id
            ORDER BY fecha_programada;
    END listar_por_equipo;

    -- Consultar mantenimientos mediante paginacion
    PROCEDURE listar_paginado(
        p_numero_pagina IN NUMBER,
        p_tamano_pagina IN NUMBER,
        p_resultado OUT SYS_REFCURSOR
    ) IS
        v_desplazamiento NUMBER;
    BEGIN
        IF p_numero_pagina IS NULL OR p_numero_pagina < 1 THEN
            RAISE_APPLICATION_ERROR(
                -20006,
                'El numero de pagina debe ser mayor o igual a 1.'
            );
        END IF;

        IF p_tamano_pagina IS NULL
           OR p_tamano_pagina < 1
           OR p_tamano_pagina > 100 THEN
            RAISE_APPLICATION_ERROR(
                -20007,
                'El tamano de pagina debe estar entre 1 y 100.'
            );
        END IF;

        v_desplazamiento :=
            (p_numero_pagina - 1) * p_tamano_pagina;

        OPEN p_resultado FOR
            SELECT
                id,
                equipo_id,
                fecha_programada,
                descripcion,
                estado
            FROM mantenimientos
            ORDER BY fecha_programada, id
            OFFSET v_desplazamiento ROWS
            FETCH NEXT p_tamano_pagina ROWS ONLY;

    END listar_paginado;

    FUNCTION contar_pendientes RETURN NUMBER IS
        v_total NUMBER;
    BEGIN
        SELECT COUNT(*)
        INTO v_total
        FROM mantenimientos
        WHERE estado = 'Pendiente';

        RETURN v_total;
    END contar_pendientes;

END pkg_mantenimientos;
/
