
-- =========================================================
-- MANTENISOFT - ORACLE DATABASE 19c
-- Paquete: PKG_EQUIPOS
-- Objetivo: Gestionar operaciones de equipos.
-- =========================================================

-- ESPECIFICACION DEL PAQUETE
CREATE OR REPLACE PACKAGE pkg_equipos AS

    -- Registrar un equipo
    PROCEDURE registrar_equipo(
        p_codigo IN VARCHAR2,
        p_nombre IN VARCHAR2,
        p_area IN VARCHAR2,
        p_fecha_ultimo_mantenimiento IN DATE,
        p_id OUT NUMBER
    );

    -- Actualizar datos de un equipo
    PROCEDURE actualizar_equipo(
        p_id IN NUMBER,
        p_nombre IN VARCHAR2,
        p_area IN VARCHAR2,
        p_fecha_ultimo_mantenimiento IN DATE
    );

    -- Consultar un equipo por ID
    PROCEDURE obtener_equipo(
        p_id IN NUMBER,
        p_codigo OUT VARCHAR2,
        p_nombre OUT VARCHAR2,
        p_area OUT VARCHAR2,
        p_fecha OUT DATE
    );

    -- Listar equipos ordenados por codigo
    PROCEDURE listar_equipos(
        p_resultado OUT SYS_REFCURSOR
    );

    -- Contar equipos registrados
    FUNCTION contar_equipos RETURN NUMBER;

END pkg_equipos;
/

-- CUERPO DEL PAQUETE
CREATE OR REPLACE PACKAGE BODY pkg_equipos AS

    PROCEDURE registrar_equipo(
        p_codigo IN VARCHAR2,
        p_nombre IN VARCHAR2,
        p_area IN VARCHAR2,
        p_fecha_ultimo_mantenimiento IN DATE,
        p_id OUT NUMBER
    ) IS
    BEGIN
        IF p_codigo IS NULL
           OR TRIM(p_codigo) IS NULL
           OR p_nombre IS NULL
           OR TRIM(p_nombre) IS NULL
           OR p_area IS NULL
           OR TRIM(p_area) IS NULL
           OR p_fecha_ultimo_mantenimiento IS NULL THEN

            RAISE_APPLICATION_ERROR(
                -20014,
                'Todos los campos del equipo son obligatorios.'
            );
        END IF;

        INSERT INTO equipos (
            id, codigo, nombre, area,
            fecha_ultimo_mantenimiento
        ) VALUES (
            seq_equipos.NEXTVAL,
            TRIM(UPPER(p_codigo)),
            TRIM(p_nombre),
            TRIM(p_area),
            p_fecha_ultimo_mantenimiento
        )
        RETURNING id INTO p_id;

    EXCEPTION
        WHEN DUP_VAL_ON_INDEX THEN
            RAISE_APPLICATION_ERROR(
                -20001,
                'El codigo del equipo ya existe.'
            );
    END registrar_equipo;


    PROCEDURE actualizar_equipo(
        p_id IN NUMBER,
        p_nombre IN VARCHAR2,
        p_area IN VARCHAR2,
        p_fecha_ultimo_mantenimiento IN DATE
    ) IS
    BEGIN
        IF p_id IS NULL
           OR p_nombre IS NULL
           OR TRIM(p_nombre) IS NULL
           OR p_area IS NULL
           OR TRIM(p_area) IS NULL
           OR p_fecha_ultimo_mantenimiento IS NULL THEN

            RAISE_APPLICATION_ERROR(
                -20015,
                'Los datos para actualizar el equipo son obligatorios.'
            );
        END IF;

        UPDATE equipos
        SET nombre = TRIM(p_nombre),
            area = TRIM(p_area),
            fecha_ultimo_mantenimiento =
                p_fecha_ultimo_mantenimiento
        WHERE id = p_id;

        IF SQL%ROWCOUNT = 0 THEN
            RAISE_APPLICATION_ERROR(
                -20002,
                'El equipo solicitado no existe.'
            );
        END IF;
    END actualizar_equipo;


    PROCEDURE obtener_equipo(
        p_id IN NUMBER,
        p_codigo OUT VARCHAR2,
        p_nombre OUT VARCHAR2,
        p_area OUT VARCHAR2,
        p_fecha OUT DATE
    ) IS
    BEGIN
        IF p_id IS NULL THEN
            RAISE_APPLICATION_ERROR(
                -20016,
                'Debe indicar el identificador del equipo.'
            );
        END IF;

        SELECT codigo, nombre, area,
               fecha_ultimo_mantenimiento
        INTO p_codigo, p_nombre, p_area, p_fecha
        FROM equipos
        WHERE id = p_id;

    EXCEPTION
        WHEN NO_DATA_FOUND THEN
            RAISE_APPLICATION_ERROR(
                -20003,
                'No se encontro el equipo solicitado.'
            );
    END obtener_equipo;

    PROCEDURE listar_equipos(
        p_resultado OUT SYS_REFCURSOR
    ) IS
    BEGIN
        OPEN p_resultado FOR
            SELECT
                id,
                codigo,
                nombre,
                area,
                fecha_ultimo_mantenimiento
            FROM equipos
            ORDER BY codigo;
    END listar_equipos;

    FUNCTION contar_equipos RETURN NUMBER IS
        v_total NUMBER;
    BEGIN
        SELECT COUNT(*)
        INTO v_total
        FROM equipos;

        RETURN v_total;
    END contar_equipos;

END pkg_equipos;
/
