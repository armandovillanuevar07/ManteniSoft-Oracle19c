
-- =========================================================
-- MANTENISOFT - ORACLE DATABASE 19c
-- Prueba: Funciones independientes
-- Objetivo: Verificar indicadores de mantenimiento.
-- =========================================================

SET SERVEROUTPUT ON;

DECLARE
    v_porcentaje NUMBER;
    v_vencidos NUMBER;
BEGIN
    -- Calcular porcentaje de completados
    v_porcentaje := fn_porcentaje_completados();

    DBMS_OUTPUT.PUT_LINE(
        'Porcentaje de mantenimientos completados: '
        || v_porcentaje || '%'
    );

    -- Contar mantenimientos vencidos
    v_vencidos := fn_contar_vencidos();

    DBMS_OUTPUT.PUT_LINE(
        'Cantidad de mantenimientos vencidos: '
        || v_vencidos
    );

    -- Validar rango del porcentaje
    IF v_porcentaje < 0 OR v_porcentaje > 100 THEN
        RAISE_APPLICATION_ERROR(
            -20030,
            'El porcentaje calculado esta fuera del rango permitido.'
        );
    END IF;

    IF v_vencidos < 0 THEN
        RAISE_APPLICATION_ERROR(
            -20031,
            'La cantidad de vencidos no puede ser negativa.'
        );
    END IF;

    DBMS_OUTPUT.PUT_LINE(
        'Pruebas de funciones finalizadas correctamente.'
    );
END;
/
