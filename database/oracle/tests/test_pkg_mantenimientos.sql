
-- =========================================================
-- MANTENISOFT - ORACLE DATABASE 19c
-- Prueba: PKG_MANTENIMIENTOS
-- Objetivo: Verificar operaciones y auditoria.
-- =========================================================

SET SERVEROUTPUT ON;

DECLARE
    v_equipo_id NUMBER;
    v_mantenimiento_id NUMBER;

    v_cursor_id NUMBER;
    v_cursor_equipo_id NUMBER;
    v_fecha_programada DATE;
    v_descripcion VARCHAR2(250);
    v_estado VARCHAR2(20);

    v_auditoria_id NUMBER;
    v_auditoria_mantenimiento_id NUMBER;
    v_accion VARCHAR2(50);
    v_usuario VARCHAR2(128);
    v_fecha_evento TIMESTAMP;
    v_observacion VARCHAR2(500);

    v_total_pendientes NUMBER;

    v_resultado SYS_REFCURSOR;
    v_auditoria SYS_REFCURSOR;

BEGIN
    -- Registrar equipo de prueba
    pkg_equipos.registrar_equipo(
        p_codigo => 'EQ-TEST-002',
        p_nombre => 'Equipo para mantenimiento',
        p_area => 'Laboratorio',
        p_fecha_ultimo_mantenimiento => DATE '2026-12-01',
        p_id => v_equipo_id
    );

    -- Programar mantenimiento
    pkg_mantenimientos.programar_mantenimiento(
        p_equipo_id => v_equipo_id,
        p_fecha_programada => DATE '2026-12-20',
        p_descripcion => 'Mantenimiento de prueba',
        p_id => v_mantenimiento_id
    );

    DBMS_OUTPUT.PUT_LINE(
        'Mantenimiento registrado: ' || v_mantenimiento_id
    );

    -- Consultar mantenimientos del equipo
    pkg_mantenimientos.listar_por_equipo(
        p_equipo_id => v_equipo_id,
        p_resultado => v_resultado
    );

    FETCH v_resultado
    INTO v_cursor_id,
         v_cursor_equipo_id,
         v_fecha_programada,
         v_descripcion,
         v_estado;

    IF v_resultado%NOTFOUND THEN
        RAISE_APPLICATION_ERROR(
            -20020,
            'No se encontro el mantenimiento de prueba.'
        );
    END IF;

    DBMS_OUTPUT.PUT_LINE(
        'Mantenimiento consultado: ' || v_estado
    );

    CLOSE v_resultado;

    -- Completar mantenimiento y registrar auditoria
    pkg_mantenimientos.completar_mantenimiento(
        p_id => v_mantenimiento_id
    );

    DBMS_OUTPUT.PUT_LINE(
        'Mantenimiento completado.'
    );

    -- Consultar auditoria
    pr_consultar_auditoria(
        p_mantenimiento_id => v_mantenimiento_id,
        p_resultado => v_auditoria
    );

    FETCH v_auditoria
    INTO v_auditoria_id,
         v_auditoria_mantenimiento_id,
         v_accion,
         v_usuario,
         v_fecha_evento,
         v_observacion;

    IF v_auditoria%NOTFOUND THEN
        RAISE_APPLICATION_ERROR(
            -20021,
            'No se encontro el registro de auditoria.'
        );
    END IF;

    DBMS_OUTPUT.PUT_LINE(
        'Accion auditada: ' || v_accion
    );

    DBMS_OUTPUT.PUT_LINE(
        'Usuario responsable: ' || v_usuario
    );

    CLOSE v_auditoria;

    -- Consultar pendientes
    v_total_pendientes :=
        pkg_mantenimientos.contar_pendientes();

    DBMS_OUTPUT.PUT_LINE(
        'Mantenimientos pendientes: ' || v_total_pendientes
    );

    ROLLBACK;

    DBMS_OUTPUT.PUT_LINE(
        'Prueba finalizada. Cambios revertidos.'
    );

EXCEPTION
    WHEN OTHERS THEN
        IF v_resultado%ISOPEN THEN
            CLOSE v_resultado;
        END IF;

        IF v_auditoria%ISOPEN THEN
            CLOSE v_auditoria;
        END IF;

        ROLLBACK;
        RAISE;
END;
/
