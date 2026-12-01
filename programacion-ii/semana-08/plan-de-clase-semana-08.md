---
title: "Semana 8: Introducción a bases de datos y SQL"
subtitle: "Programación II para Analistas de Datos · ITLA · Prof. Oliver Díaz Ynoa"
lang: es-DO
---

# Ficha de la sesión

| Elemento | Detalle |
|---|---|
| Módulo | III: Manejo, limpieza y automatización de datasets |
| Semana | 8 de 13 |
| Enfoque | Datos estructurados |
| Duración | 3 horas (180 minutos), incluye receso de 10 minutos |
| Prerrequisitos | Limpieza de datos con pandas (semana 6) y automatización (semana 7) |
| Herramientas | SQL Server (Developer o Express) y SQL Server Management Studio (SSMS) |
| Base de datos | `TelcoRD`: 4 tablas (Sucursales, Planes, Clientes, Facturas), creada con `datos/crear_base_TelcoRD.sql` |
| Metodología | Exposición breve + codificación en vivo en SSMS + taller de exploración |
| Evaluación de la semana | Práctica Semana 8 (5 pts) + hoja de presentación (0.5 pts) + foro |

**Antes de la clase.** Los estudiantes deben tener instalados SQL Server y SSMS. Dedica los primeros minutos del Bloque 1 a verificar que todos se conectan a `localhost` con autenticación de Windows. Quien no pueda instalar sigue la clase en pareja con un compañero.

# Objetivo de la semana

Que el estudiante **entienda qué es una base de datos relacional, lea su modelo y explore tablas y esquemas en SQL Server** como primer paso para extraer datos de forma confiable.

**Objetivos específicos:**

1. Explicar la diferencia entre guardar datos en archivos sueltos y en una base de datos.
2. Identificar tablas, filas, columnas, tipos de datos, llaves primarias y llaves foráneas.
3. Leer un modelo relacional y describir sus relaciones uno a muchos (1:N).
4. Crear la base `TelcoRD` ejecutando un script en SSMS.
5. Explorar el esquema con `INFORMATION_SCHEMA` y los datos con `SELECT TOP` y `COUNT(*)`.

**Indicadores de logro:**

- Dibuja el modelo de TelcoRD y señala cada PK y cada FK.
- Responde, con una consulta, cuántas filas tiene cada tabla.
- Explica con sus palabras por qué `IdPlan` aparece en dos tablas.

# Agenda de la clase (3 horas)

| Tiempo | Bloque | Actividad | Técnica |
|---|---|---|---|
| 0:00 – 0:10 | Apertura | ¿Dónde viven los datos de una empresa? | Pregunta detonante |
| 0:10 – 0:35 | Bloque 1 | Bases de datos, SQL Server y SSMS | Exposición + verificación de instalación |
| 0:35 – 1:05 | Bloque 2 | El modelo relacional: tablas, llaves y relaciones | Exposición + lectura del diagrama |
| 1:05 – 1:15 | Receso | | |
| 1:15 – 1:40 | Bloque 3 | Crear TelcoRD: tablas y tipos de datos | Codificación en vivo |
| 1:40 – 2:05 | Bloque 4 | Explorar tablas y esquemas | Codificación en vivo + parejas |
| 2:05 – 2:45 | Taller guiado | Exploración guiada de TelcoRD | Parejas |
| 2:45 – 3:00 | Cierre | Quiz, ticket de salida, práctica y foro | Evaluación formativa |

# Desarrollo de la clase

## Apertura (10 min): ¿dónde viven los datos de una empresa?

Pregunta a la clase: **"Si mañana un cliente de Claro cambia de plan, ¿en cuántos archivos de Excel habría que corregirlo?"** Deja que respondan desde su experiencia: el reporte de facturación, el de retención, el de ventas, el del call center…

Cierra la conversación con la idea central: cuando los datos están copiados en muchos archivos, cada copia se desactualiza por su lado. Una **base de datos** guarda cada dato **una sola vez** y todos consultan la misma fuente.

**Preguntas para la clase:**

1. ¿Qué pasa si dos reportes dicen números distintos para el mismo mes?
2. ¿Quién decide cuál es "la versión buena"?
3. En las semanas 6 y 7 limpiamos provincias mal escritas. ¿Cómo se evitaría ese problema desde el origen?

## Bloque 1 (25 min): bases de datos, SQL Server y SSMS

| Concepto | Qué es | En TelcoRD |
|---|---|---|
| Base de datos | Conjunto organizado de tablas relacionadas | `TelcoRD` |
| SGBD | El programa que guarda y protege los datos | SQL Server |
| Cliente | El programa con el que escribimos consultas | SQL Server Management Studio (SSMS) |
| SQL | El lenguaje para pedir y modificar datos | `SELECT`, `CREATE TABLE`, `INSERT`… |

Muestra en SSMS: conectarse a `localhost` con autenticación de Windows, el **Explorador de objetos** (Bases de datos → TelcoRD → Tablas) y la ventana de **Nueva consulta**. Enseña a ejecutar con **F5** y a ejecutar solo una selección.

> **Nota para el docente:** los problemas de instalación más comunes son el nombre del servidor (`localhost`, `.\SQLEXPRESS` si instalaron Express) y el certificado. En SSMS 20 o superior hay que marcar *Trust server certificate* al conectarse.

## Bloque 2 (30 min): el modelo relacional

Una base relacional organiza los datos en **tablas**. Cada tabla describe una sola cosa: planes, sucursales, clientes, facturas.

- **Fila (registro):** un elemento concreto, por ejemplo un cliente.
- **Columna (campo):** un atributo con un **tipo de dato** fijo, por ejemplo `FechaAlta DATE`.
- **Llave primaria (PK):** identifica cada fila sin repetirse. En Clientes es `IdCliente`.
- **Llave foránea (FK):** una columna que apunta a la PK de otra tabla. `Clientes.IdPlan` apunta a `Planes.IdPlan`.
- **Relación 1:N:** un plan tiene muchos clientes, pero cada cliente tiene un solo plan.

Proyecta el diagrama de TelcoRD (está en la presentación) y léelo con la clase: un plan → muchos clientes; una sucursal → muchos clientes; un cliente → muchas facturas.

**Comprueba la comprensión:** ¿por qué la tabla Clientes no guarda el precio del plan? (Porque el precio vive en Planes. Si cambia, se corrige en un solo lugar y todos los clientes de ese plan ven el precio nuevo.)

**Actividad en parejas (5 min):** ¿qué tabla agregarían para guardar las recargas de los clientes prepago? ¿Qué columnas tendría y cuál sería su FK?

## Bloque 3 (25 min): crear TelcoRD

Abre `crear_base_TelcoRD.sql` en SSMS y ejecútalo completo con F5. El script borra la base si ya existía, la crea, crea las cuatro tablas y carga los datos.

Así se define una tabla:

{{code:s8_create}}

| Tipo en SQL Server | Para qué se usa | Ejemplo |
|---|---|---|
| `INT` | Números enteros | `IdCliente`, `GBIncluidos` |
| `DECIMAL(10,2)` | Dinero: 10 dígitos, 2 decimales exactos | `Monto`, `PrecioMensual` |
| `NVARCHAR(n)` | Texto con tildes y ñ, hasta `n` caracteres | `Nombre`, `Provincia` |
| `DATE` | Fechas sin hora | `FechaAlta`, `Periodo` |
| `BIT` | Sí/No (1/0) | `Pagada` |

- `NOT NULL` obliga a que el dato exista: lo que en la semana 6 limpiábamos después, aquí se **impide desde el origen**.
- `REFERENCES` crea la llave foránea: SQL Server no deja registrar un cliente con un plan que no existe.

> **Nota para el docente:** relaciona cada restricción con un problema de la semana 6. `NOT NULL` evita los montos vacíos; `DECIMAL` evita el monto guardado como texto «RD$1,823.10»; la FK evita el cliente con un plan inventado.

## Bloque 4 (25 min): explorar tablas y esquemas

Antes de analizar, se explora: qué tablas hay, qué columnas tienen y cómo se ven los datos.

{{code:s8_tablas}}

{{code:s8_esquema}}

`INFORMATION_SCHEMA` es el "catálogo" de la base: describe las tablas y columnas. Es estándar, así que funciona igual en otras bases de datos.

{{code:s8_top}}

`TOP 5` trae solo las primeras filas: es el equivalente a `df.head()`. En tablas grandes, nunca se ejecuta `SELECT *` sin `TOP` o sin un filtro.

{{code:s8_conteo}}

{{code:s8_planes}}

Y la relación en acción: con un `JOIN` cada cliente "trae" los datos de su plan.

{{code:s8_relacion}}

> **Nota para el docente:** el `JOIN` se estudia a fondo la semana próxima. Aquí basta con que vean que la FK `IdPlan` es el puente entre las dos tablas.

# Taller guiado (40 min): exploración de TelcoRD

**Consigna (en parejas).** Respondan cada pregunta con una consulta y copien la consulta y su resultado en un documento.

1. ¿Cuántas tablas tiene TelcoRD y cómo se llaman?
2. ¿Qué columnas tiene la tabla Facturas y de qué tipo es cada una?
3. ¿Cuántas filas tiene cada tabla?
4. ¿Qué columna une Facturas con Clientes? ¿Y Clientes con Sucursales?
5. Muestren las 10 facturas más recientes (pista: `ORDER BY Periodo DESC`).
6. Dibujen el modelo de TelcoRD a mano o en draw.io, con PK, FK y el tipo de relación.

**Resultado esperado:** 4 tablas; Facturas con 5 columnas (`int`, `int`, `date`, `decimal`, `bit`); 6 sucursales, 6 planes, 120 clientes y 619 facturas; `IdCliente` une Facturas con Clientes e `IdSucursal` une Clientes con Sucursales.

# Cierre (15 min)

- **Quiz en Moodle (5 preguntas):** PK y FK, tipos de datos, relación 1:N, `TOP`, `INFORMATION_SCHEMA`.
- **Ticket de salida:** "¿Qué tabla de tu trabajo o de tu vida diaria (colmado, banco, universidad) podrías modelar? Nombra su PK."
- **Presentación de la práctica y del foro.**

# Práctica Semana 8 (5 puntos)

Archivo: `practica-semana-08.ipynb`. Se entregan las consultas `.sql`, las capturas de sus resultados en SSMS y el PDF con hoja de presentación (0.5 pts).

| # | Ejercicio | Puntos |
|---|---|---|
| 1 | Crear TelcoRD y comprobar el conteo de filas | 0.5 |
| 2 | Describir cada tabla con INFORMATION_SCHEMA | 0.75 |
| 3 | Identificar PK, FK y relaciones; dibujar el modelo | 1.0 |
| 4 | Explorar datos con TOP, ORDER BY y COUNT | 1.0 |
| 5 | Diseñar la tabla Recargas (CREATE TABLE con PK y FK) | 1.0 |
| 6 | Reflexión: ¿qué errores de la semana 6 evitaría este diseño? | 0.75 |

## Rúbrica

| Criterio | Peso | Excelente | Necesita mejorar |
|---|---|---|---|
| Consultas correctas | 40 % | Cada consulta corre y responde la pregunta | Errores o respuestas copiadas sin consulta |
| Comprensión del modelo | 35 % | PK, FK y relaciones bien identificadas y explicadas | Confunde PK con FK o no explica relaciones |
| Presentación | 25 % | Capturas legibles, consultas ordenadas y comentadas | Capturas cortadas o sin orden |

# Foro Semana 8: "Los datos de mi trabajo"

**Aporte (antes del miércoles):** describe dónde se guardan los datos en tu trabajo o en un negocio que conozcas (Excel, sistema, base de datos). ¿Qué problema de duplicados o versiones has visto?

**Réplica (dos, antes del domingo):** a un compañero, propón cómo organizaría sus datos en dos o tres tablas relacionadas.

# Errores comunes y cómo corregirlos

| Error | Por qué pasa | Cómo corregirlo |
|---|---|---|
| "Invalid object name 'Clientes'" | La consulta corre en `master`, no en TelcoRD | `USE TelcoRD;` o elegir la base en el desplegable |
| No conecta a `localhost` | Instalaron Express | Usar `.\SQLEXPRESS` como servidor |
| Error de certificado al conectar | SSMS 20+ exige cifrado | Marcar *Trust server certificate* |
| `SELECT *` tarda o cuelga SSMS | Tabla grande sin filtro | Usar `TOP` o `WHERE` |
| Conflicto con la FOREIGN KEY | Se inserta un cliente con un plan inexistente | Insertar primero el plan |

# Glosario

- **Base de datos relacional:** conjunto de tablas relacionadas mediante llaves.
- **SGBD:** sistema que administra la base de datos (SQL Server).
- **Llave primaria (PK):** columna que identifica cada fila sin repetirse.
- **Llave foránea (FK):** columna que referencia la PK de otra tabla.
- **Esquema:** la estructura de la base: tablas, columnas, tipos y relaciones.
- **T-SQL:** el dialecto de SQL que usa SQL Server.

# Recursos recomendados

- Microsoft Learn: "Instalación de SQL Server Developer Edition" y "Descarga de SQL Server Management Studio (SSMS)".
- Microsoft Learn: "Tipos de datos (Transact-SQL)".
- Script de la clase: `semana-08/datos/crear_base_TelcoRD.sql` en el repositorio del curso.
