# Gestión de entornos de ManteniSoft

## 1. Introducción

ManteniSoft contempla tres entornos principales para organizar el desarrollo, la validación y la futura ejecución de la aplicación: desarrollo, pruebas y producción.

Esta separación permite controlar los cambios, verificar las funcionalidades y reducir el riesgo de introducir errores. Además, se contempla la preparación técnica para una futura migración hacia Oracle Database 19c.

## 2. Entorno de desarrollo (Development)

Es el entorno utilizado para programar, modificar y ejecutar las funcionalidades de ManteniSoft.

- Sistema operativo: macOS.
- Arquitectura del equipo: Apple Silicon.
- Lenguaje: Python 3.14.10.
- Framework: Flask.
- ORM: Flask-SQLAlchemy y SQLAlchemy.
- Base de datos operativa: SQLite.
- Editor: Visual Studio Code.
- Entorno virtual: `.venv`.
- Control de versiones: Git.
- Repositorio remoto: GitHub.

En este entorno se desarrollan y verifican localmente los cambios antes de integrarlos en la rama `develop`.

## 3. Entorno de pruebas (Testing)

Se utiliza para comprobar que las funcionalidades de ManteniSoft trabajen correctamente y que los cambios no afecten las funcionalidades existentes.

Características:

- Herramienta de pruebas: pytest 9.2.0.
- Complemento de cobertura: pytest-cov 7.1.0.
- Base de datos: SQLite aislada para las pruebas.
- Ejecución local: `python -m pytest -v`.
- Ejecución con cobertura: `python -m pytest --cov=app --cov-report=term-missing --cov-fail-under=100 -v`.
- Integración continua: GitHub Actions.

Las pruebas automatizadas verifican:

- Funcionalidades web de la aplicación.
- Registro y consulta de equipos.
- Programación y finalización de mantenimientos.
- Indicadores y filtros del módulo Seguimiento.
- Validaciones y reglas de negocio.
- Servicios y entidades del dominio.
- Contratos y adaptadores de repositorios.
- Configuración de los motores de base de datos.
- Fábrica de repositorios.
- Componentes de conexión Oracle mediante simulaciones.
- Comportamiento de la aplicación Flask.
- Rendimiento de inserción y conteo de 10 000 registros en SQLite.

### 3.1 Resultados de la última ejecución

En la última ejecución local se obtuvieron los siguientes resultados:

| Indicador | Resultado |
|---|---:|
| Pruebas automatizadas ejecutadas | 95 |
| Pruebas aprobadas | 95 |
| Pruebas fallidas | 0 |
| Tiempo de ejecución | 0.67 segundos |
| Sentencias evaluadas | 313 |
| Sentencias cubiertas | 313 |
| Cobertura de sentencias | 100 % |

La cobertura indicada corresponde a cobertura de sentencias y no necesariamente a cobertura de ramas.

Las pruebas de persistencia e integración utilizan SQLite. Los componentes relacionados con Oracle se verifican mediante simulaciones cuando corresponde, sin establecer conexiones reales con Oracle Database 19c.

## 4. Integración continua (CI)

ManteniSoft utiliza GitHub Actions para automatizar la validación del código.

El flujo configurado ejecuta las pruebas automatizadas cuando se realizan eventos de integración en las ramas `main` y `develop`.

El proceso contempla:

1. Obtener el código del repositorio.
2. Configurar Python 3.14.
3. Instalar las dependencias de `requirements.txt`.
4. Ejecutar las pruebas mediante pytest y pytest-cov.
5. Verificar que la cobertura de sentencias alcance el mínimo configurado del 100 %.

Esta automatización permite detectar errores antes de integrar cambios en las ramas principales.

El flujo implementado corresponde a integración continua (CI). No se ha configurado un proceso de despliegue continuo (CD).

## 5. Entorno de producción (Production)

Representa el entorno previsto para utilizar la aplicación de manera estable.

La configuración contempla:

- Modo de depuración de Flask desactivado