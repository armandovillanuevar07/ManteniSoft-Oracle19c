# Arquitectura técnica de ManteniSoft

## 1. Descripción general

ManteniSoft es una aplicación web desarrollada con Python y Flask para gestionar equipos y sus respectivos mantenimientos. Como parte del proceso de reingeniería, el sistema evolucionó hacia una arquitectura por capas que separa la presentación, la lógica de negocio, el dominio y el acceso a datos.

La aplicación utiliza SQLite como motor de persistencia operativo. Además, incorpora una estructura de configuración y scripts SQL orientados a una futura migración hacia Oracle Database 19c.

La arquitectura busca mejorar la modularidad, mantenibilidad, capacidad de pruebas y posibilidad de incorporar nuevos motores de base de datos.

## 2. Diagrama de arquitectura

```mermaid
flowchart TD
    A[Usuario] --> B[Navegador web]
    B --> C[Flask]
    C --> D[Rutas y controladores]
    D --> E[Servicios]
    E --> F[Modelos de dominio]
    E --> G[Contratos de repositorios]
    G --> H[Fábrica de repositorios]
    H --> I[Adaptadores SQLite]
    I --> J[(SQLite)]
    D --> K[Plantillas HTML]
    K --> B
    L[Pruebas automatizadas pytest] --> E
    L --> I
    M[GitHub Actions] --> L
    N[Scripts SQL y PL/SQL] -.-> O[Oracle Database 19c]
```

**Nota:** Oracle Database 19c representa la arquitectura objetivo de migración. Su conexión y sus repositorios no están implementados ni ejecutados en el entorno actual.

## 3. Capas y componentes principales

### 3.1. Capa de presentación

Está formada por las plantillas HTML ubicadas en `app/templates/` y los recursos estáticos de `app/static/`.

Permite al usuario interactuar con las funcionalidades del sistema mediante las siguientes páginas:

- Panel principal.
- Gestión de equipos.
- Gestión de mantenimientos.
- Seguimiento de actividades.

### 3.2. Capa de aplicación

Está implementada mediante Flask y contiene las rutas definidas en `app/routes.py`.

Las rutas reciben las solicitudes HTTP, validan los filtros de consulta, gestionan mensajes y delegan las operaciones de negocio a los servicios correspondientes.

Los servicios se obtienen desde `app.extensions`, evitando construir directamente la lógica de negocio dentro de los controladores.

### 3.3. Capa de servicios

Se encuentra en `app/services/` y concentra la lógica de negocio.

Sus componentes principales son:

- `equipos_service.py`: coordina el registro, consulta y conteo de equipos.
- `mantenimientos_service.py`: gestiona la programación, finalización, consulta y seguimiento de mantenimientos.

Esta capa permite reutilizar las reglas de negocio y probarlas independientemente de las rutas web.

### 3.4. Capa de dominio

Se encuentra en `app/domain/` y contiene las entidades que representan los conceptos principales del sistema:

- `equipo.py`: representa un equipo.
- `mantenimiento.py`: representa un mantenimiento y su relación con un equipo.

Los objetos de dominio utilizan estructuras de datos independientes de los modelos de persistencia de SQLAlchemy.

### 3.5. Capa de repositorios

Se encuentra en `app/repositories/` y define la abstracción del acceso a los datos.

Está organizada en:

- Contratos base: establecen las operaciones que deben implementar los repositorios.
- Adaptadores SQLite: implementan las operaciones de persistencia mediante SQLAlchemy.
- `repository_factory.py`: selecciona y construye los repositorios según el motor configurado.

Actualmente, SQLite es el motor implementado. La selección de Oracle está contemplada en la fábrica, pero sus repositorios están pendientes de desarrollo.

### 3.6. Capa de persistencia

El sistema utiliza SQLAlchemy para administrar la persistencia de los datos en SQLite.

Los modelos ORM se encuentran en `app/models.py`:

- `Equipo`: almacena código, nombre, área y fecha del último mantenimiento.
- `Mantenimiento`: almacena el equipo asociado, fecha programada, descripción y estado.

La estructura objetivo para Oracle Database 19c se encuentra en `database/oracle/`, donde se organizan los scripts DDL, paquetes PL/SQL, procedimientos, funciones y pruebas SQL.

Estos scripts constituyen los artefactos de diseño para la futura migración y no representan una instalación ejecutada en Oracle.

### 3.7. Capa de calidad e integración continua

El proyecto utiliza pytest y pytest-cov para ejecutar pruebas automatizadas y medir la cobertura de sentencias.

Las pruebas están organizadas en:

- `tests/unit/`: pruebas unitarias.
- `tests/integration/`: pruebas de integración.
- `tests/performance/`: pruebas de rendimiento.
- `tests/test_app.py`: pruebas de funcionalidades de la aplicación.

GitHub Actions permite ejecutar automáticamente las pruebas mediante el flujo de integración continua configurado en `.github/workflows/tests.yml`.

## 4. Módulo de seguimiento

El módulo Seguimiento permite consultar los mantenimientos registrados y clasificarlos según su estado y fecha programada.

Los filtros disponibles son:

- **Todos:** muestra todos los mantenimientos.
- **Pendiente:** muestra actividades pendientes cuya fecha programada es igual o posterior al día actual.
- **Vencido:** muestra actividades pendientes cuya fecha programada es anterior al día actual.
- **Completado:** muestra las actividades cuyo estado es Completado.

Los indicadores del panel principal presentan el total de mantenimientos, pendientes, completados y vencidos.

## 5. Flujo de funcionamiento

1. El usuario accede a ManteniSoft desde un navegador web.
2. Flask recibe la solicitud y ejecuta la ruta correspondiente.
3. El controlador obtiene el servicio registrado en `app.extensions`.
4. El servicio procesa las reglas de negocio y utiliza los contratos de repositorio.
5. La fábrica determina los adaptadores de persistencia según el motor configurado.
6. El repositorio SQLite ejecuta las operaciones mediante SQLAlchemy.
7. Los resultados retornan al servicio y posteriormente al controlador.
8. Flask presenta la respuesta utilizando las plantillas HTML.

## 6. Estructura del proyecto relacionada con la arquitectura

- `app/__init__.py`: inicialización de Flask y registro de servicios.
- `app/routes.py`: rutas y controladores.
- `app/domain/`: entidades del dominio.
- `app/services/`: lógica de negocio.
- `app/repositories/`: contratos, adaptadores y fábrica de repositorios.
- `app/database/`: configuración y conexión de bases de datos.
- `app/models.py`: modelos ORM y configuración de SQLAlchemy.
- `app/templates/`: plantillas HTML.
- `app/static/`: recursos estáticos.
- `database/oracle/`: scripts DDL y PL/SQL para Oracle 19c.
- `tests/`: pruebas unitarias, de integración y rendimiento.
- `config.py`: configuración de los entornos.
- `requirements.txt`: dependencias principales.
- `requirements-oracle.txt`: dependencias previstas para el entorno Oracle.
- `.github/workflows/tests.yml`: configuración de integración continua.
- `run.py`: punto de entrada para ejecutar la aplicación.

## 7. Consideraciones técnicas y migración a Oracle 19c

La arquitectura utiliza SQLite como motor operativo para el desarrollo y las pruebas actuales. La separación mediante contratos y adaptadores facilita la incorporación futura de Oracle Database 19c sin modificar directamente las reglas de negocio de los servicios.

Para la futura migración se han considerado los siguientes elementos:

- Configuración independiente del motor de base de datos.
- Preparación de la conexión mediante la biblioteca `python-oracledb`.
- Dependencias Oracle separadas en `requirements-oracle.txt`.
- Scripts DDL para la creación de tablas, secuencias e índices.
- Paquetes, procedimientos y funciones PL/SQL para centralizar operaciones de base de datos.
- Planificación de adaptadores de repositorio específicos para Oracle.
- Pruebas posteriores de compatibilidad, integración y rendimiento en un entorno Oracle 19c.

La validación automatizada ejecutada actualmente se realiza sobre SQLite. La conexión, ejecución de scripts y pruebas reales sobre Oracle 19c quedan como actividades pendientes para una futura implementación.

## 8. Conclusión

La reingeniería de ManteniSoft permite pasar de una estructura con responsabilidades concentradas en las rutas y modelos hacia una arquitectura modular basada en servicios, dominio y repositorios.

Esta organización mejora la separación de responsabilidades, facilita las pruebas automatizadas y establece una base técnica para una futura migración empresarial hacia Oracle Database 19c.