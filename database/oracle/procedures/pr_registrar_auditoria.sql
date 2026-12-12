-- =========================================================
-- MANTENISOFT - ORACLE DATABASE 19c
-- Procedimiento: PR_REGISTRAR_AUDITORIA
-- Objetivo: Registrar eventos de mantenimiento.
-- =========================================================

CREATE OR REPLACE PROCEDURE pr_registrar_auditoria(
    p_mantenimiento_id IN NUMBER,
    p_accion IN VARCHAR2,
    p_observacion IN VARCHAR2 DEFAULT NULL
)
IS
    v_usuario VARCHAR2(128);
    v_existe NUMBER;
BEGIN
    v_usuario := SYS_CONTEXT('USERENV', 'SESSION_USER');

    IF p_mantenimiento_id IS NULL
       OR p_accion IS NULL
       OR TRIM(p_accion) IS NULL THEN

        RAISE_APPLICATION_ERROR(
            -20011,
            'El mantenimiento y la accion son obligatorios.'
        );
    END IF;

    SELECT COUNT(*)
    INTO v_existe
    FROM mantenimientos
    WHERE id = p_mantenimiento_id;

    IF v_existe = 0 THEN
        RAISE_APPLICATION_ERROR(
            -20012,
            'El mantenimiento que se desea auditar no existe.'
        );
    END IF;

    INSERT INTO auditoria_mantenimientos (
        id,
        mantenimiento_id,
        accion,
        usuario,
        fecha_evento,
        observacion
    ) VALUES (
        seq_auditoria_mantenimientos.NEXTVAL,
        p_mantenimiento_id,
        UPPER(TRIM(p_accion)),
        v_usuario,
        SYSTIMESTAMP,
        p_observacion
    );

    -- La transaccion queda bajo el control del invocador.

END pr_registrar_auditoria;
/