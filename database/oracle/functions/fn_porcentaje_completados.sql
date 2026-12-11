
-- =========================================================
-- MANTENISOFT - ORACLE DATABASE 19c
-- Funcion: FN_PORCENTAJE_COMPLETADOS
-- Objetivo: Calcular porcentaje de mantenimientos completados.
-- =========================================================

CREATE OR REPLACE FUNCTION fn_porcentaje_completados
RETURN NUMBER
IS
    v_total NUMBER;
    v_completados NUMBER;
BEGIN
    SELECT COUNT(*)
    INTO v_total
    FROM mantenimientos;

    IF v_total = 0 THEN
        RETURN 0;
    END IF;

    SELECT COUNT(*)
    INTO v_completados
    FROM mantenimientos
    WHERE estado = 'Completado';

    RETURN ROUND(
        (v_completados / v_total) * 100,
        2
    );
END fn_porcentaje_completados;
/
