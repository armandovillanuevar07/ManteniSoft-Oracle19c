SET SERVEROUTPUT ON;

DECLARE
    v_cursor SYS_REFCURSOR;
    v_id NUMBER;
    v_equipo_id NUMBER;
    v_fecha DATE;
    v_descripcion VARCHAR2(250);
    v_estado VARCHAR2(20);
    v_total NUMBER := 0;
BEGIN
    -- Consultar la primera pagina con dos registros.
    pkg_mantenimientos.listar_paginado(
        p_numero_pagina => 1,
        p_tamano_pagina => 2,
        p_resultado => v_cursor
    );

    LOOP
        FETCH v_cursor INTO
            v_id,
            v_equipo_id,
            v_fecha,
            v_descripcion,
            v_estado;

        EXIT WHEN v_cursor%NOTFOUND;
        v_total := v_total + 1;
    END LOOP;

    CLOSE v_cursor;

    IF v_total > 2 THEN
        RAISE_APPLICATION_ERROR(
            -20060,
            'La primera pagina excede el tamano solicitado.'
        );
    END IF;

    DBMS_OUTPUT.PUT_LINE(
        'Registros obtenidos en la primera pagina: ' || v_total
    );

    -- Validar numero de pagina incorrecto.
    BEGIN
        pkg_mantenimientos.listar_paginado(
            p_numero_pagina => 0,
            p_tamano_pagina => 2,
            p_resultado => v_cursor
        );

        RAISE_APPLICATION_ERROR(
            -20061,
            'No se rechazo el numero de pagina invalido.'
        );

    EXCEPTION
        WHEN OTHERS THEN
            IF SQLCODE != -20006 THEN
                RAISE;
            END IF;

            DBMS_OUTPUT.PUT_LINE(
                'Validacion de numero de pagina: correcta.'
            );
    END;

    -- Validar tamano de pagina superior al limite.
    BEGIN
        pkg_mantenimientos.listar_paginado(
            p_numero_pagina => 1,
            p_tamano_pagina => 101,
            p_resultado => v_cursor
        );

        RAISE_APPLICATION_ERROR(
            -20062,
            'No se rechazo el tamano de pagina invalido.'
        );

    EXCEPTION
        WHEN OTHERS THEN
            IF SQLCODE != -20007 THEN
                RAISE;
            END IF;

            DBMS_OUTPUT.PUT_LINE(
                'Validacion de tamano de pagina: correcta.'
            );
    END;

    DBMS_OUTPUT.PUT_LINE(
        'Pruebas de paginacion finalizadas correctamente.'
    );

EXCEPTION
    WHEN OTHERS THEN
        IF v_cursor%ISOPEN THEN
            CLOSE v_cursor;
        END IF;
        RAISE;
END;
/