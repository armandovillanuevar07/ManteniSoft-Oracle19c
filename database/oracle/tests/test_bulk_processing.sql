SET SERVEROUTPUT ON;

DECLARE
    v_equipo_id NUMBER;
    v_mantenimiento_id NUMBER;
    v_actualizados NUMBER;
    v_fecha DATE;
    v_total NUMBER;
BEGIN
    -- Crear un equipo de prueba.
    pkg_equipos.registrar_equipo(
        p_codigo => 'EQ-TEST-003',
        p_nombre => 'Equipo para prueba masiva',
        p_area => 'Pruebas',
        p_fecha_ultimo_mantenimiento => DATE '2026-12-01',
        p_id => v_equipo_id
    );

    -- Registrar dos mantenimientos pendientes.
    pkg_mantenimientos.programar_mantenimiento(
        p_equipo_id => v_equipo_id,
        p_fecha_programada => DATE '2026-12-20',
        p_descripcion => 'Mantenimiento masivo 1',
        p_id => v_mantenimiento_id
    );

    pkg_mantenimientos.programar_mantenimiento(
        p_equipo_id => v_equipo_id,
        p_fecha_programada => DATE '2026-12-21',
        p_descripcion => 'Mantenimiento masivo 2',
        p_id => v_mantenimiento_id
    );

    -- Ejecutar la reprogramación masiva.
    pr_reprogramar_pendientes_lote(
        p_equipo_id => v_equipo_id,
        p_nueva_fecha => DATE '2027-01-15',
        p_actualizados => v_actualizados
    );

    IF v_actualizados != 2 THEN
        RAISE_APPLICATION_ERROR(
            -20050,
            'Se esperaban 2 registros actualizados.'
        );
    END IF;

    -- Verificar que ambos registros tengan la nueva fecha.
    SELECT COUNT(*)
    INTO v_total
    FROM mantenimientos
    WHERE equipo_id = v_equipo_id
      AND fecha_programada = DATE '2027-01-15'
      AND estado = 'Pendiente';

    IF v_total != 2 THEN
        RAISE_APPLICATION_ERROR(
            -20051,
            'La verificacion de fechas no fue satisfactoria.'
        );
    END IF;

    DBMS_OUTPUT.PUT_LINE(
        'Prueba masiva correcta. Registros actualizados: '
        || v_actualizados
    );

    ROLLBACK;

EXCEPTION
    WHEN OTHERS THEN
        ROLLBACK;
        RAISE;
END;
/