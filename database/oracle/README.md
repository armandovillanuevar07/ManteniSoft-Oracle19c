# ManteniSoft – Arquitectura Oracle Database 19c

## 1. Objetivo

Esta carpeta contiene los scripts SQL y PL/SQL propuestos para la evolución de ManteniSoft desde SQLite hacia Oracle Database 19c.

La solución busca centralizar las operaciones de persistencia, implementar lógica de negocio en paquetes PL/SQL, incorporar auditoría y mejorar el procesamiento y la consulta de datos.

**Estado del proyecto:** los scripts están diseñados y preparados para una futura instalación. No se ha instalado ni ejecutado Oracle Database 19c, por indicación del docente.

## 2. Estructura

- `ddl/`: creación de tablas, secuencias, índices y datos iniciales.
- `packages/`: paquetes de gestión de equipos y mantenimientos.
- `procedures/`: procedimientos independientes de auditoría y procesamiento masivo.
- `functions/`: funciones para indicadores de mantenimiento.
- `tests/`: pruebas PL/SQL preparadas para validar los componentes.
- `install.sql`: script central que organiza la instalación.

## 3. Componentes principales

### Tablas

- `EQUIPOS`: almacena los datos de los equipos.
- `MANTENIMIENTOS`: registra las actividades de mantenimiento.
- `AUDITORIA_MANTENIMIENTOS`: conserva los eventos de auditoría.

### Paquetes PL/SQL

- `PKG_EQUIPOS`: registra, actualiza, consulta y cuenta equipos.
- `PKG_MANTENIMIENTOS`: programa y completa mantenimientos, consulta por equipo, realiza consultas paginadas y cuenta pendientes.

### Procedimientos independientes

- `PR_REGISTRAR_AUDITORIA`: registra eventos de auditoría.
- `PR_CONSULTAR_AUDITORIA`: consulta los eventos registrados.
- `PR_REPROGRAMAR_PENDIENTES_LOTE`: reprograma mantenimientos pendientes mediante `BULK COLLECT` y `FORALL`.

### Funciones

- `FN_PORCENTAJE_COMPLETADOS`: calcula el porcentaje de mantenimientos completados.
- `FN_CONTAR_VENCIDOS`: cuenta los mantenimientos pendientes vencidos.

## 4. Tecnologías y características

- Oracle Database 19c como motor de base de datos objetivo.
- SQL y PL/SQL para operaciones y lógica de persistencia.
- Secuencias para generación de identificadores.
- Restricciones e índices para integridad y rendimiento.
- `SYS_REFCURSOR` para consultas.
- `OFFSET` y `FETCH NEXT` para paginación.
- `BULK COLLECT` y `FORALL` para procesamiento masivo.
- `RAISE_APPLICATION_ERROR` para gestionar errores.
- Auditoría de operaciones de mantenimiento.

## 5. Orden de instalación previsto

El archivo `install.sql` organiza la instalación de la siguiente manera:

1. Creación de tablas y secuencias.
2. Creación de la tabla de auditoría.
3. Inserción de datos iniciales.
4. Compilación de `PKG_EQUIPOS`.
5. Creación de `PR_REGISTRAR_AUDITORIA`.
6. Compilación de `PKG_MANTENIMIENTOS`.
7. Creación de funciones.
8. Creación de procedimientos adicionales.

El script de datos iniciales está previsto para una ejecución única sobre un esquema preparado.

## 6. Pruebas preparadas

Los archivos de `tests/` contemplan:

- Operaciones del paquete de equipos.
- Programación, finalización y auditoría de mantenimientos.
- Validación de funciones.
- Procesamiento masivo.
- Consulta paginada y validación de parámetros.

Estas pruebas son propuestas de validación y no representan resultados de ejecución real en Oracle 19c.

## 7. Integración futura con Flask

La arquitectura Python contempla separar las rutas, los servicios y los repositorios.

La conexión con Oracle se plantea mediante el controlador `python-oracledb`, utilizando variables de entorno para configurar las credenciales y los datos de conexión.

La integración deberá validarse cuando se disponga de una instancia Oracle 19c.

## 8. Consideraciones

- No almacenar credenciales directamente en los scripts.
- Ejecutar la instalación en un esquema autorizado.
- Revisar los errores de compilación antes de ejecutar las pruebas.
- Controlar las transacciones desde la aplicación o el cliente que invoque los procedimientos.
- Validar el rendimiento y la compatibilidad en una instancia Oracle real antes de un despliegue productivo.

**Nota académica:** la implementación Oracle constituye una arquitectura objetivo documentada y preparada para validación futura. Las pruebas automatizadas Python ejecutadas en el proyecto no deben confundirse con pruebas de integración real contra Oracle Database 19c.