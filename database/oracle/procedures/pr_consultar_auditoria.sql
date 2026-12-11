
-- =========================================================
-- MANTENISOFT - ORACLE DATABASE 19c
-- Procedimiento: PR_CONSULTAR_AUDITORIA
-- Objetivo: Consultar historial de auditoria.
-- =========================================================

CREATE OR REPLACE PROCEDURE pr_consultar_auditoria(
    p_mantenimiento_id IN NUMBER,
    p_resultado OUT SYS_REFCURSOR
)
IS
BEGIN
    IF p_mantenimiento_id IS NULL THEN
        RAISE_APPLICATION_ERROR(
            -20013,
            'Debe indicar el mantenimiento que desea consultar.'
        );
    END IF;

    OPEN p_resultado FOR
        SELECT
            id,
            mantenimiento_id,
            accion,
            usuario,
            fecha_evento,
            observacion
        FROM auditoria_mantenimientos
        WHERE mantenimiento_id = p_mantenimiento_id
        ORDER BY fecha_evento DESC;

END pr_consultar_auditoria;
/
