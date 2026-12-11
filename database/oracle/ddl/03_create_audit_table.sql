
-- =========================================================
-- MANTENISOFT - ORACLE DATABASE 19c
-- Script: 03_create_audit_table.sql
-- Objetivo: Registrar auditoria de operaciones.
-- =========================================================

CREATE TABLE auditoria_mantenimientos (
    id NUMBER(10)
        CONSTRAINT pk_auditoria_mantenimientos PRIMARY KEY,
    mantenimiento_id NUMBER(10)
        CONSTRAINT nn_auditoria_mantenimiento NOT NULL,
    accion VARCHAR2(50)
        CONSTRAINT nn_auditoria_accion NOT NULL,
    usuario VARCHAR2(128)
        CONSTRAINT nn_auditoria_usuario NOT NULL,
    fecha_evento TIMESTAMP DEFAULT SYSTIMESTAMP
        CONSTRAINT nn_auditoria_fecha NOT NULL,
    observacion VARCHAR2(500),

    CONSTRAINT fk_auditoria_mantenimiento
        FOREIGN KEY (mantenimiento_id)
        REFERENCES mantenimientos(id)
);

CREATE SEQUENCE seq_auditoria_mantenimientos
    START WITH 1
    INCREMENT BY 1
    NOCACHE
    NOCYCLE;

CREATE INDEX idx_auditoria_mantenimiento
    ON auditoria_mantenimientos(mantenimiento_id);

CREATE INDEX idx_auditoria_fecha
    ON auditoria_mantenimientos(fecha_evento);
