
-- =========================================================
-- MANTENISOFT - ORACLE DATABASE 19c
-- Script: 01_create_tables.sql
-- Objetivo: Crear tablas, secuencias e indices.
-- =========================================================

-- Tabla de equipos
CREATE TABLE equipos (
    id NUMBER(10)
        CONSTRAINT pk_equipos PRIMARY KEY,
    codigo VARCHAR2(20)
        CONSTRAINT uq_equipos_codigo UNIQUE
        CONSTRAINT nn_equipos_codigo NOT NULL,
    nombre VARCHAR2(100)
        CONSTRAINT nn_equipos_nombre NOT NULL,
    area VARCHAR2(100)
        CONSTRAINT nn_equipos_area NOT NULL,
    fecha_ultimo_mantenimiento DATE
        CONSTRAINT nn_equipos_fecha NOT NULL
);

-- Tabla de mantenimientos
CREATE TABLE mantenimientos (
    id NUMBER(10)
        CONSTRAINT pk_mantenimientos PRIMARY KEY,
    equipo_id NUMBER(10)
        CONSTRAINT nn_mantenimientos_equipo NOT NULL,
    fecha_programada DATE
        CONSTRAINT nn_mantenimientos_fecha NOT NULL,
    descripcion VARCHAR2(250)
        CONSTRAINT nn_mantenimientos_desc NOT NULL,
    estado VARCHAR2(20) DEFAULT 'Pendiente'
        CONSTRAINT nn_mantenimientos_estado NOT NULL,

    CONSTRAINT fk_mantenimientos_equipos
        FOREIGN KEY (equipo_id)
        REFERENCES equipos(id),

    CONSTRAINT ck_mantenimientos_estado
        CHECK (estado IN ('Pendiente', 'Completado'))
);

-- Secuencias para identificadores
CREATE SEQUENCE seq_equipos
    START WITH 1
    INCREMENT BY 1
    NOCACHE
    NOCYCLE;

CREATE SEQUENCE seq_mantenimientos
    START WITH 1
    INCREMENT BY 1
    NOCACHE
    NOCYCLE;

-- Indices para consultas frecuentes
CREATE INDEX idx_mantenimientos_equipo
    ON mantenimientos(equipo_id);

CREATE INDEX idx_mantenimientos_fecha
    ON mantenimientos(fecha_programada);

CREATE INDEX idx_mantenimientos_estado
    ON mantenimientos(estado);
