-- =========================================================
-- MANTENISOFT - ORACLE DATABASE 19c
-- Procedimiento: PR_REPROGRAMAR_PENDIENTES_LOTE
-- Objetivo: Reprogramar mantenimientos pendientes vigentes.
-- Tecnicas: BULK COLLECT y FORALL.
-- =========================================================

CREATE OR REPLACE PROCEDURE pr_reprogramar_pendientes_lote(
    p_equipo_id IN NUMBER,
    p_nueva_fecha IN DATE,
    p_actualizados OUT NUMBER
)
IS
    TYPE t_ids_mantenimiento IS TABLE OF
        mantenimientos.id%TYPE;

    v_ids t_ids_mantenimiento;
    v_existe NUMBER;

BEGIN
    p_actualizados := 0;

    IF p_equipo_id IS NULL OR p_nueva_fecha IS NULL THEN
        RAISE_APPLICATION_ERROR(
            -20040,
            'El equipo y la nueva fecha son obligatorios.'
        );
    END IF;

    IF p_nueva_fecha < TRUNC(SYSDATE) THEN
        RAISE_APPLICATION_ERROR(
            -20042,
            'La nueva fecha no puede ser anterior al dia actual.'
        );
    END IF;

    SELECT COUNT(*)
    INTO v_existe
    FROM equipos
    WHERE id = p_equipo_id;

    IF v_existe = 0 THEN
        RAISE_APPLICATION_ERROR(
            -20041,
            'El equipo solicitado no existe.'
        );
    END IF;

    SELECT id
    BULK COLLECT INTO v_ids
    FROM mantenimientos
    WHERE equipo_id = p_equipo_id
      AND estado = 'Pendiente'
      AND fecha_programada >= TRUNC(SYSDATE);

    IF v_ids.COUNT > 0 THEN

        FORALL i IN 1..v_ids.COUNT
            UPDATE mantenimientos
            SET fecha_programada = p_nueva_fecha
            WHERE id = v_ids(i);

        p_actualizados := SQL%ROWCOUNT;

    END IF;

END pr_reprogramar_pendientes_lote;
/