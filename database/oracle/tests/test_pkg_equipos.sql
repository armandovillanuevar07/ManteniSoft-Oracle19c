
-- =========================================================
-- MANTENISOFT - ORACLE DATABASE 19c
-- Prueba: PKG_EQUIPOS
-- Objetivo: Verificar operaciones del paquete.
-- =========================================================

SET SERVEROUTPUT ON;

DECLARE
    v_id NUMBER;
    v_codigo VARCHAR2(20);
    v_nombre VARCHAR2(100);
    v_area VARCHAR2(100);
    v_fecha DATE;
    v_total NUMBER;
BEGIN
    -- Registrar equipo
    pkg_equipos.registrar_equipo(
        p_codigo => 'EQ-TEST-001',
        p_nombre => 'Equipo de prueba',
        p_area => 'Laboratorio',
        p_fecha_ultimo_mantenimiento => DATE '2026-12-01',
        p_id => v_id
    );

    DBMS_OUTPUT.PUT_LINE(
        'Equipo registrado. ID: ' || v_id
    );

    -- Consultar equipo
    pkg_equipos.obtener_equipo(
        p_id => v_id,
        p_codigo => v_codigo,
        p_nombre => v_nombre,
        p_area => v_area,
        p_fecha => v_fecha
    );

    DBMS_OUTPUT.PUT_LINE(
        'Equipo consultado: ' || v_codigo || ' - ' || v_nombre
    );

    -- Actualizar equipo
    pkg_equipos.actualizar_equipo(
        p_id => v_id,
        p_nombre => 'Equipo de prueba actualizado',
        p_area => 'Mantenimiento',
        p_fecha_ultimo_mantenimiento => DATE '2026-12-10'
    );

    -- Contar equipos
    v_total := pkg_equipos.contar_equipos();

    DBMS_OUTPUT.PUT_LINE(
        'Total de equipos: ' || v_total
    );

    ROLLBACK;
    DBMS_OUTPUT.PUT_LINE('Prueba finalizada. Cambios revertidos.');

END;
/
