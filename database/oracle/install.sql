-- =========================================================
-- MANTENISOFT - ORACLE DATABASE 19c
-- Script central de instalacion
-- =========================================================

SET SERVEROUTPUT ON;

WHENEVER SQLERROR EXIT SQL.SQLCODE;
WHENEVER OSERROR EXIT FAILURE;

PROMPT ==========================================
PROMPT 1. CREACION DE TABLAS Y SECUENCIAS
PROMPT ==========================================

@@ddl/01_create_tables.sql

PROMPT ==========================================
PROMPT 2. CREACION DE TABLA DE AUDITORIA
PROMPT ==========================================

@@ddl/03_create_audit_table.sql

PROMPT ==========================================
PROMPT 3. DATOS INICIALES (EJECUCION UNICA)
PROMPT ==========================================

@@ddl/02_insert_sample_data.sql

PROMPT ==========================================
PROMPT 4. PAQUETE DE EQUIPOS
PROMPT ==========================================

@@packages/pkg_equipos.sql

PROMPT ==========================================
PROMPT 5. PROCEDIMIENTO DE REGISTRO DE AUDITORIA
PROMPT ==========================================

@@procedures/pr_registrar_auditoria.sql

PROMPT ==========================================
PROMPT 6. PAQUETE DE MANTENIMIENTOS
PROMPT ==========================================

@@packages/pkg_mantenimientos.sql

PROMPT ==========================================
PROMPT 7. FUNCIONES
PROMPT ==========================================

@@functions/fn_porcentaje_completados.sql
@@functions/fn_contar_vencidos.sql

PROMPT ==========================================
PROMPT 8. PROCEDIMIENTOS ADICIONALES
PROMPT ==========================================

@@procedures/pr_consultar_auditoria.sql
@@procedures/pr_reprogramar_pendientes_lote.sql

PROMPT ==========================================
PROMPT INSTALACION FINALIZADA SIN ERRORES
PROMPT ==========================================