
-- =========================================================
-- MANTENISOFT - ORACLE DATABASE 19c
-- Funcion: FN_CONTAR_VENCIDOS
-- Objetivo: Contar mantenimientos pendientes vencidos.
-- =========================================================

CREATE OR REPLACE FUNCTION fn_contar_vencidos
RETURN NUMBER
IS
    v_total NUMBER;
BEGIN
    SELECT COUNT(*)
    INTO v_total
    FROM mantenimientos
    WHERE estado = 'Pendiente'
      AND fecha_programada < TRUNC(SYSDATE);

    RETURN v_total;
END fn_contar_vencidos;
/
