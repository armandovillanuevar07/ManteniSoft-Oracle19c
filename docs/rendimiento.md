# Prueba de rendimiento de ManteniSoft

## 1. Objetivo

Evaluar el comportamiento de ManteniSoft ante una carga de 10 000 registros de mantenimiento, midiendo el tiempo requerido para insertar los registros y ejecutar una consulta de conteo en una base de datos SQLite.

## 2. Entorno de ejecución

- Sistema operativo: macOS.
- Arquitectura: Apple Silicon.
- Lenguaje: Python 3.14.10.
- Motor de base de datos: SQLite.
- Framework: Flask y Flask-SQLAlchemy.
- ORM: SQLAlchemy.
- Herramienta de pruebas: pytest 9.2.0.
- Entorno: máquina local de desarrollo.

## 3. Resultados obtenidos

| Indicador | Resultado |
|---|---:|
| Registros insertados | 10 000 |
| Tiempo de inserción | 0.1308 segundos |
| Tiempo de consulta COUNT(*) | 0.0016 segundos |
| Pruebas de rendimiento aprobadas | 1 |
| Pruebas fallidas | 0 |

Los tiempos corresponden a la ejecución registrada en el entorno local descrito anteriormente.

## 4. Análisis

La prueba permitió insertar correctamente 10 000 registros de mantenimiento en SQLite en aproximadamente 0.13 segundos.

Posteriormente, se ejecutó una consulta `COUNT(*)`, que obtuvo el total de registros en aproximadamente 0.0016 segundos.

Estos resultados permiten evaluar el comportamiento de las operaciones de inserción y conteo en el escenario de prueba. Sin embargo, no representan una medición integral del rendimiento de todas las operaciones de la aplicación.

Los tiempos obtenidos dependen de las características del hardware, el sistema operativo, el motor de base de datos y las condiciones de ejecución.

## 5. Limitaciones

- La prueba se ejecutó únicamente con SQLite.
- No se realizaron pruebas de concurrencia ni de múltiples usuarios.
- No se evaluaron consultas complejas ni operaciones simultáneas.
- No se realizaron mediciones contra Oracle Database 19c.
- Los resultados corresponden a un entorno local y no a un entorno de producción.
- No se realizó una comparación de rendimiento entre motores de bases de datos.

## 6. Conclusión

La prueba de rendimiento fue aprobada y permitió verificar la inserción de 10 000 registros y su posterior conteo en una base de datos SQLite temporal.

Los resultados constituyen una referencia inicial del comportamiento de ManteniSoft en el entorno de desarrollo utilizado.

Para la futura migración a Oracle Database 19c será necesario ejecutar pruebas en una instancia real, utilizando condiciones controladas, volúmenes de datos equivalentes y métricas comparables.