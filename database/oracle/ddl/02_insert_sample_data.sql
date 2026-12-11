
-- =========================================================
-- MANTENISOFT - ORACLE DATABASE 19c
-- Script: 02_insert_sample_data.sql
-- Objetivo: Insertar datos iniciales de prueba.
-- =========================================================

DECLARE
    v_equipo_1 NUMBER;
    v_equipo_2 NUMBER;
BEGIN
    -- Registrar primer equipo
    INSERT INTO equipos (
        id, codigo, nombre, area,
        fecha_ultimo_mantenimiento
    ) VALUES (
        seq_equipos.NEXTVAL,
        'EQ-001',
        'Compresora Industrial',
        'Mantenimiento',
        DATE '2026-11-15'
    )
    RETURNING id INTO v_equipo_1;

    -- Registrar segundo equipo
    INSERT INTO equipos (
        id, codigo, nombre, area,
        fecha_ultimo_mantenimiento
    ) VALUES (
        seq_equipos.NEXTVAL,
        'EQ-002',
        'Bomba Hidraulica',
        'Produccion',
        DATE '2026-11-20'
    )
    RETURNING id INTO v_equipo_2;

    -- Registrar mantenimientos asociados
    INSERT INTO mantenimientos (
        id, equipo_id, fecha_programada,
        descripcion, estado
    ) VALUES (
        seq_mantenimientos.NEXTVAL,
        v_equipo_1,
        DATE '2026-12-15',
        'Inspeccion preventiva general',
        'Pendiente'
    );

    INSERT INTO mantenimientos (
        id, equipo_id, fecha_programada,
        descripcion, estado
    ) VALUES (
        seq_mantenimientos.NEXTVAL,
        v_equipo_2,
        DATE '2026-12-18',
        'Revision de sistema hidraulico',
        'Pendiente'
    );

    COMMIT;
END;
/
