# Documentación de casos de prueba – ManteniSoft

## 1. Objetivo

Documentar la estrategia de pruebas y los casos representativos utilizados para verificar la calidad funcional y técnica de ManteniSoft después de su proceso de reingeniería.

La validación comprende las funcionalidades web, las reglas de negocio, los servicios, los repositorios SQLite, los modelos de dominio, la configuración de bases de datos y los componentes de preparación para una futura migración hacia Oracle Database 19c.

Se utilizan pruebas de caja negra, caja blanca, unitarias, de integración y rendimiento para comprobar el comportamiento del sistema y detectar posibles errores.

## 2. Entorno de pruebas

- Aplicación: ManteniSoft.
- Lenguaje: Python 3.14.10.
- Framework web: Flask.
- ORM: Flask-SQLAlchemy y SQLAlchemy.
- Base de datos operativa de pruebas: SQLite.
- Herramienta de automatización: pytest 9.2.0.
- Medición de cobertura: pytest-cov 7.1.0.
- Entorno de ejecución: macOS, Apple Silicon.
- Integración continua: GitHub Actions.
- Motor Oracle 19c: contemplado como objetivo de migración, sin instalación ni ejecución real.

Las pruebas utilizan bases de datos SQLite aisladas y mecanismos de simulación para verificar componentes relacionados con Oracle sin establecer una conexión real con dicho motor.

## 3. Plan formal de pruebas

### 3.1 Objetivo del plan

Establecer las actividades, técnicas y criterios necesarios para verificar la calidad de ManteniSoft después de su reingeniería, comprobando el funcionamiento de las diferentes capas de la arquitectura y la correcta integración entre sus componentes.

### 3.2 Alcance

Las pruebas comprenden:

- Registro y consulta de equipos.
- Programación y finalización de mantenimientos.
- Consulta y filtrado de actividades.
- Validaciones de datos y reglas de negocio.
- Servicios de equipos y mantenimientos.
- Entidades del dominio.
- Contratos y adaptadores de repositorios SQLite.
- Configuración de los motores de base de datos.
- Fábrica de repositorios.
- Comportamiento de la conexión Oracle mediante simulaciones.
- Inicialización de la aplicación Flask.
- Pruebas de rendimiento mediante la inserción de 10 000 mantenimientos.
- Cobertura de sentencias del código de aplicación.

No se incluyen pruebas de conexión real con Oracle 19c, concurrencia multiusuario, seguridad avanzada ni despliegue en producción.

### 3.3 Estrategia de pruebas

Se utilizan las siguientes técnicas:

**Pruebas de caja negra:** verifican el comportamiento observable mediante solicitudes HTTP y resultados funcionales, sin depender directamente de la implementación interna.

**Pruebas de caja blanca:** verifican condiciones, métodos y componentes internos de la aplicación, incluyendo configuraciones, modelos y comportamiento de los servicios.

**Pruebas unitarias:** comprueban componentes de manera aislada mediante dependencias controladas y simulaciones.

**Pruebas de integración:** verifican la interacción entre servicios, repositorios y SQLite.

**Pruebas de rendimiento:** evalúan la inserción y consulta de 10 000 registros en SQLite, midiendo los tiempos de ejecución.

### 3.4 Herramientas utilizadas

- Python 3.14.10.
- Flask y Flask-SQLAlchemy.
- SQLAlchemy.
- pytest.
- pytest-cov.
- SQLite.
- Flask test_client.
- GitHub Actions.
- Mecanismos de simulación para las pruebas de componentes Oracle.

### 3.5 Criterios de aceptación

Las pruebas se consideran satisfactorias cuando:

- Las operaciones válidas producen los resultados esperados.
- Los datos obligatorios y formatos inválidos son rechazados.
- Los códigos duplicados y equipos inexistentes son controlados.
- Los servicios aplican correctamente las reglas de negocio.
- Los repositorios SQLite realizan las operaciones esperadas.
- Los filtros e indicadores de mantenimiento presentan resultados consistentes.
- La configuración selecciona correctamente el motor solicitado.
- Los componentes de conexión Oracle responden correctamente en los escenarios simulados.
- La prueba de rendimiento procesa los 10 000 registros previstos.
- Todas las pruebas automatizadas finalizan correctamente.
- La cobertura de sentencias alcanza el umbral mínimo del 100 %.

### 3.6 Condiciones de ejecución

Las pruebas se ejecutan en un entorno Python aislado mediante el entorno virtual del proyecto.

La persistencia se valida utilizando SQLite, mientras que las pruebas relacionadas con Oracle utilizan simulaciones y no requieren una instancia real de Oracle Database 19c.

Los resultados se verifican mediante aserciones automatizadas. La cobertura se mide mediante pytest-cov y se exige un mínimo del 100 % de sentencias cubiertas.

La ejecución completa se realiza mediante:

`python -m pytest --cov=app --cov-report=term-missing --cov-fail-under=100 -v`

## 4. Casos de prueba

### CP-01: Registro correcto de un equipo

- Función automatizada: `test_registrar_equipo`.
- Tipo: Caja negra.
- Objetivo: comprobar que el sistema registre un equipo cuando se proporcionan
  todos los datos obligatorios.
- Datos de entrada:
  - Código: EQ-001.
  - Nombre: Bomba principal.
  - Área: Planta.
  - Fecha del último mantenimiento: 2026-10-15.
- Procedimiento:
  1. Enviar una solicitud POST a `/equipos`.
  2. Proporcionar los datos del equipo.
  3. Seguir la redirección y revisar la respuesta.
- Resultado esperado: respuesta HTTP 200 y presencia del código EQ-001
  en la página.
- Resultado obtenido: satisfactorio; la prueba verifica el código EQ-001
  en la respuesta.
- Estado: APROBADO.

### CP-02: Registro de equipo con campos vacíos

- Función automatizada: `test_registrar_equipo_campos_vacios`.
- Tipo: Caja negra.
- Objetivo: comprobar que el sistema impida registrar un equipo cuando
  falta un dato obligatorio.
- Datos de entrada:
  - Código: vacío.
  - Nombre: Bomba principal.
  - Área: Planta.
  - Fecha: 2026-10-15.
- Procedimiento:
  1. Enviar una solicitud POST a `/equipos`.
  2. Dejar vacío el campo código.
  3. Revisar el mensaje mostrado por la aplicación.
- Resultado esperado: mostrar el mensaje
  "Todos los campos son obligatorios."
- Resultado obtenido: satisfactorio; la prueba comprueba la presencia
  del mensaje de validación.
- Estado: APROBADO.

### CP-03: Registro de un código de equipo duplicado

- Función automatizada: `test_registrar_equipo_codigo_duplicado`.
- Tipo: Caja negra.
- Objetivo: verificar que el sistema no permita registrar dos equipos
  con el mismo código.
- Datos de entrada:
  - Primer equipo: EQ-001, Bomba principal.
  - Segundo equipo: EQ-001, Bomba secundaria.
- Procedimiento:
  1. Registrar el primer equipo.
  2. Intentar registrar otro equipo utilizando el mismo código.
  3. Revisar el mensaje de respuesta.
- Resultado esperado: mostrar el mensaje
  "Ya existe un equipo con ese código."
- Resultado obtenido: satisfactorio; la prueba comprueba el mensaje
  de duplicidad.
- Estado: APROBADO.

### CP-04: Programación correcta de un mantenimiento

- Función automatizada: `test_programar_mantenimiento`.
- Tipo: Caja negra.
- Objetivo: comprobar que se pueda programar un mantenimiento para
  un equipo previamente registrado.
- Datos de entrada:
  - Equipo: EQ-001.
  - Fecha programada: 2026-11-15.
  - Descripción: Inspeccion preventiva.
- Procedimiento:
  1. Registrar un equipo de prueba.
  2. Obtener su identificador.
  3. Enviar una solicitud POST a `/mantenimientos`.
  4. Revisar la respuesta.
- Resultado esperado: respuesta HTTP 200 y presencia de la descripción
  "Inspeccion preventiva".
- Resultado obtenido: satisfactorio; la prueba verifica que la descripción
  aparezca en la respuesta.
- Estado: APROBADO.

### CP-05: Programación de mantenimiento con fecha inválida

- Función automatizada: `test_programar_mantenimiento_fecha_invalida`.
- Tipo: Caja negra.
- Objetivo: verificar que el sistema valide el formato de la fecha
  antes de registrar un mantenimiento.
- Datos de entrada:
  - Equipo: EQ-001.
  - Fecha programada: fecha-invalida.
  - Descripción: Inspección preventiva.
- Procedimiento:
  1. Registrar un equipo de prueba.
  2. Obtener su identificador.
  3. Enviar una solicitud POST a `/mantenimientos` con una fecha inválida.
  4. Revisar el mensaje de respuesta.
- Resultado esperado: mostrar el mensaje
  "La fecha ingresada no es válida."
- Resultado obtenido: satisfactorio; la prueba comprueba la presencia
  del mensaje de validación.
- Estado: APROBADO.

### CP-06: Finalización de un mantenimiento

- Función automatizada: `test_completar_mantenimiento`.
- Tipo: Caja negra.
- Objetivo: comprobar que un mantenimiento pendiente pueda cambiar
  al estado Completado.
- Datos de entrada:
  - Equipo: EQ-001.
  - Fecha programada: 2026-11-15.
  - Descripción: Cambio de filtros.
  - Estado inicial: Pendiente.
- Procedimiento:
  1. Registrar un equipo de prueba.
  2. Crear un mantenimiento pendiente.
  3. Enviar una solicitud POST a la ruta de finalización del mantenimiento.
  4. Revisar la respuesta.
- Resultado esperado: respuesta HTTP 200 y presencia del estado
  "Completado".
- Resultado obtenido: satisfactorio; la prueba comprueba que el estado
  Completado aparezca en la respuesta.
- Estado: APROBADO.

### CP-07: Visualización de todos los mantenimientos

- Función automatizada: `test_seguimiento_muestra_todos`.
- Tipo: Caja negra.
- Objetivo: verificar que el módulo de seguimiento muestre los registros
  cuando se selecciona el filtro Todos.
- Datos de entrada:
  - Dos mantenimientos pendientes con fechas anteriores al día actual.
  - Un mantenimiento pendiente con fecha posterior al día actual.
  - Un mantenimiento con estado Completado.
  - Filtro: Todos.
- Procedimiento:
  1. Crear los registros de prueba.
  2. Consultar `/seguimiento?estado=Todos`.
  3. Verificar la presencia de las cuatro descripciones.
- Resultado esperado: mostrar los mantenimientos vencidos, pendientes
  y completados.
- Resultado obtenido: satisfactorio; la prueba comprueba que las cuatro
  descripciones estén presentes.
- Estado: APROBADO.

### CP-08: Filtrado de mantenimientos vencidos

- Función automatizada: `test_seguimiento_filtra_vencidos`.
- Tipo: Caja negra.
- Objetivo: comprobar que el filtro Vencido muestre únicamente los
  mantenimientos pendientes cuya fecha programada sea anterior al día actual.
- Datos de entrada:
  - Dos mantenimientos pendientes con fechas anteriores al día actual.
  - Un mantenimiento pendiente con fecha posterior al día actual.
  - Un mantenimiento con estado Completado.
  - Filtro: Vencido.
- Procedimiento:
  1. Crear los registros de prueba.
  2. Consultar `/seguimiento?estado=Vencido`.
  3. Comprobar qué descripciones aparecen y cuáles quedan excluidas.
- Resultado esperado: mostrar los dos mantenimientos vencidos y excluir
  el pendiente futuro y el completado.
- Resultado obtenido: satisfactorio; la prueba verifica la presencia de
  los dos registros vencidos y la ausencia de los otros dos.
- Estado: APROBADO.

### CP-09: Verificar configuración del entorno de pruebas

- **Tipo:** Caja blanca.
- **Prueba automatizada:** `test_configuracion_testing`.
- **Descripción:** Verificar que la aplicación seleccione correctamente la configuración de pruebas cuando la variable `FLASK_ENVIRONMENT` tiene el valor `testing`.
- **Entrada:** Variable de entorno `FLASK_ENVIRONMENT=testing`.
- **Resultado esperado:** La propiedad interna `app.config['TESTING']` debe ser `True`.
- **Resultado obtenido:** La prueba verificó que `TESTING` es `True`.
- **Estado:** Aprobado.

### CP-10: Verificar configuración del entorno de producción

- **Tipo:** Caja blanca.
- **Prueba automatizada:** `test_configuracion_produccion`.
- **Descripción:** Comprobar que la aplicación cargue la configuración de producción.
- **Entrada:** Variable de entorno `FLASK_ENVIRONMENT=production`.
- **Resultado esperado:** `DEBUG` debe ser `False` y `TESTING` debe ser `False`.
- **Resultado obtenido:** La prueba verificó ambas propiedades.
- **Estado:** Aprobado.

### CP-11: Verificar representación del modelo Equipo

- **Tipo:** Caja blanca.
- **Prueba automatizada:** `test_representacion_equipo`.
- **Descripción:** Comprobar directamente el método `__repr__()` del modelo Equipo.
- **Entrada:** Equipo con código `EQ-TEST` y nombre `Bomba de prueba`.
- **Resultado esperado:** `<Equipo EQ-TEST: Bomba de prueba>`.
- **Resultado obtenido:** La representación generada coincidió con el resultado esperado.
- **Estado:** Aprobado.

### CP-12: Verificar representación del modelo Mantenimiento

- **Tipo:** Caja blanca.
- **Prueba automatizada:** `test_representacion_mantenimiento`.
- **Descripción:** Comprobar directamente el método `__repr__()` del modelo Mantenimiento.
- **Entrada:** Mantenimiento con identificador `1` y estado `Pendiente`.
- **Resultado esperado:** `<Mantenimiento 1: Pendiente>`.
- **Resultado obtenido:** La representación generada coincidió con el resultado esperado.
- **Estado:** Aprobado.

### CP-13: Programación con descripción compuesta por espacios

- **Tipo:** Caja negra.
- **Prueba automatizada:** `test_programar_mantenimiento_descripcion_solo_espacios`.
- **Descripción:** Verificar que el sistema rechace una descripción que contiene únicamente espacios en blanco.
- **Datos de entrada:**
  - Equipo: identificador 1.
  - Fecha programada: 2026-12-15.
  - Descripción: cinco espacios en blanco.
- **Resultado esperado:** Mostrar el mensaje "Todos los campos son obligatorios." y no registrar el mantenimiento.
- **Resultado obtenido:** La prueba automatizada fue aprobada y verificó el mensaje de validación.
- **Estado:** APROBADO.

### CP-14: Programación con identificador de equipo no numérico

- **Tipo:** Caja negra.
- **Prueba automatizada:** `test_programar_mantenimiento_equipo_id_no_numerico`.
- **Descripción:** Comprobar que el sistema rechace un identificador de equipo que no pueda convertirse a entero.
- **Datos de entrada:**
  - Equipo: ABC.
  - Fecha programada: 2026-12-15.
  - Descripción: Inspección preventiva.
- **Resultado esperado:** Mostrar el mensaje "Todos los campos son obligatorios." y no registrar el mantenimiento.
- **Resultado obtenido:** La prueba automatizada fue aprobada y verificó el mensaje de validación.
- **Estado:** APROBADO.

## 5. Resumen de resultados

### 5.1 Casos de prueba documentados

Se documentaron 14 casos representativos de prueba:

- Casos de caja negra: 10.
- Casos de caja blanca: 4.
- Casos aprobados: 14.
- Casos fallidos: 0.

### 5.2 Resultados de las pruebas automatizadas

En la última ejecución se obtuvieron los siguientes resultados:

| Indicador | Resultado |
|---|---:|
| Pruebas automatizadas ejecutadas | 95 |
| Pruebas aprobadas | 95 |
| Pruebas fallidas | 0 |
| Tiempo de ejecución | 0.67 segundos |
| Sentencias evaluadas | 313 |
| Sentencias cubiertas | 313 |
| Cobertura de sentencias | 100 % |

Distribución de las pruebas automatizadas:

| Categoría | Pruebas |
|---|---:|
| Pruebas funcionales de la aplicación | 25 |
| Pruebas unitarias | 39 |
| Pruebas de integración | 30 |
| Pruebas de rendimiento | 1 |
| **Total** | **95** |

La cobertura obtenida corresponde a cobertura de sentencias, no a cobertura de ramas.

### 5.3 Integración continua

El proyecto utiliza GitHub Actions para ejecutar automáticamente las pruebas cuando se realizan cambios mediante `push` o `pull_request` hacia las ramas `main` y `develop`.

El flujo verifica la instalación de dependencias, ejecuta las pruebas automatizadas y exige una cobertura mínima del 100 % de sentencias.

### 5.4 Validación de la preparación para Oracle

Se incorporaron componentes de configuración y conexión destinados a una futura integración con Oracle Database 19c. Su comportamiento se verifica mediante pruebas unitarias con simulaciones (*mocks*).

No se realizó una conexión ni ejecución real sobre Oracle Database 19c, debido a que su instalación y ejecución no forman parte de los requisitos establecidos para esta evaluación.

## 6. Observaciones

1. La separación entre servicios, dominio y repositorios permite organizar las responsabilidades del sistema.
2. Los servicios centralizan las reglas de negocio y las validaciones.
3. Los contratos de repositorio definen las operaciones que deben implementar los adaptadores de persistencia.
4. El adaptador SQLite permite ejecutar las operaciones actuales de persistencia.
5. La fábrica de repositorios centraliza la selección del motor de base de datos.
6. La configuración Oracle contempla variables de entorno para los parámetros de conexión.
7. Las pruebas unitarias permiten verificar componentes de manera aislada.
8. Las pruebas de integración comprueban la interacción entre servicios y repositorios.
9. La prueba de rendimiento evalúa la inserción y consulta de 10 000 registros utilizando SQLite.
10. La integración continua automatiza la validación del proyecto mediante GitHub Actions.

## 7. Análisis, limitaciones y recomendaciones

### 7.1 Análisis de resultados

Los resultados muestran que las 95 pruebas automatizadas fueron aprobadas y que se alcanzó una cobertura del 100 % de sentencias del código de aplicación evaluado.

La arquitectura reestructurada permite separar las responsabilidades de presentación, lógica de negocio, dominio y persistencia. Esto facilita el mantenimiento, las pruebas y la incorporación futura de nuevos adaptadores de base de datos.

La validación de rendimiento demuestra el comportamiento del sistema en un escenario de carga de 10 000 registros sobre SQLite. Este resultado no debe interpretarse como una medición del rendimiento de Oracle Database 19c.

### 7.2 Limitaciones

- No se realizaron pruebas de conexión real con Oracle Database 19c.
- Los componentes Oracle fueron verificados mediante simulaciones cuando correspondía.
- No se realizaron pruebas de concurrencia con múltiples usuarios.
- No se evaluó el rendimiento de la aplicación sobre Oracle Database 19c.
- La prueba de carga de 10 000 registros se ejecutó únicamente con SQLite.
- El flujo de GitHub Actions implementa integración continua (CI); no se ha configurado un despliegue continuo (CD).
- No se realizaron pruebas avanzadas de seguridad ni una validación en un entorno de producción.

### 7.3 Recomendaciones

1. Implementar los adaptadores de repositorio para Oracle Database 19c.
2. Ejecutar pruebas de integración contra una instancia Oracle cuando se disponga del entorno.
3. Validar la correspondencia entre los modelos actuales y el esquema relacional Oracle.
4. Evaluar el rendimiento con diferentes volúmenes de información.
5. Incorporar pruebas de concurrencia y seguridad.
6. Implementar un flujo de despliegue continuo cuando exista un entorno de destino.
7. Mantener actualizados los casos de prueba y los indicadores de calidad después de cada modificación.