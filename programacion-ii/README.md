# Programación II — Python para analistas de datos

**Tecnólogo en Analítica y Ciencia de Datos · ITLA**
Facilitador: Oliver Díaz Ynoa · Modalidad virtual · 13 semanas · 4 módulos · Clases de 3 horas · Plataforma: Moodle (evaluaciones también por Teams)

## Módulos

| Módulo | Nombre | Semanas del cronograma |
|---|---|---|
| I | Programación orientada al análisis de datos | 1 y 2 |
| II | Estructuras, funciones y procesamiento de datos | 3 a 5 |
| III | Manejo, limpieza y automatización de datasets | 6 a 10 |
| IV | Análisis y visualización | 11 a 13 (incluye el proyecto integrador) |

## Cronograma oficial

| Semana | Módulo | Tema | Enfoque | Actividad práctica |
|---|---|---|---|---|
| 1 | I | Introducción a la programación aplicada a datos | Contexto profesional y rol de la programación | Exploración básica de un dataset real |
| 2 | I | Estructuras de control para análisis de datos | Lógica aplicada | Reglas condicionales sobre un conjunto de datos |
| 3 | II | Estructuras de datos para analítica | Organización eficiente de la información | Construcción de estructuras a partir de información real |
| 4 | II | Funciones aplicadas al procesamiento de datos | Reutilización y modularidad | Funciones para limpieza y transformación |
| 5 | II | Introducción al manejo de datos con Python | Datos reales | Carga y exploración de un dataset abierto |
| 6 | III | Limpieza y transformación de datos | Preparación de datos | Limpieza estructurada con criterios definidos |
| 7 | III | Automatización de procesos analíticos | Eficiencia operativa | Script que automatiza limpieza y resumen |
| 8 | III | Introducción a bases de datos y SQL | Datos estructurados | Exploración de tablas y esquemas |
| 9 | III | Consultas SQL para análisis de datos | Extracción de información | Consultas para preguntas de negocio |
| 10 | III | Integración Python y SQL | Flujo analítico completo | Pipeline simple: consulta SQL + análisis en Python |
| 11 | IV | Análisis exploratorio de datos | Interpretación | EDA guiado con conclusiones escritas |
| 12 | IV | Proyecto integrador: desarrollo | Aplicación profesional | Definición, preparación y desarrollo de la solución |
| 13 | IV | Por confirmar (probablemente presentación del proyecto integrador) | | |

## Estado del material

| Carpeta | Módulo | Contenido que se dio | Plan | Presentación | Práctica | Preguntas |
|---|---|---|---|---|---|---|
| [semana-01](semana-01/) | I | Presentación de la materia + Python de 0 a 10 | — | ✅ Canva | — | ✅ |
| semana-02 | I | Variables y operaciones | — | — | — | — |
| [semana-03](semana-03/) | I | Estructuras de control | — | ⚠️ sección de la plantilla | ✅ | ✅ |
| [semana-05](semana-05/) | II | Funciones | ✅ | ✅ Canva | 📄 dentro del plan | ✅ |
| [semana-06](semana-06/) | III | Limpieza y transformación de datos | ✅ | ✅ Canva | ✅ | ✅ |
| [semana-07](semana-07/) | III | Automatización de procesos analíticos | ✅ | ✅ Canva | ✅ | ✅ |
| [semana-08](semana-08/) | III | Introducción a bases de datos y SQL (SQL Server) | ✅ | ✅ Canva | ✅ | ✅ |
| [semana-09](semana-09/) | III | Consultas SQL para análisis de datos | ✅ | ✅ Canva | ✅ | ✅ |
| [semana-10](semana-10/) | III | Integración Python y SQL | ✅ | ✅ Canva | ✅ | ✅ |
| [semana-11](semana-11/) | IV | Análisis exploratorio de datos | ✅ | ✅ Canva | ✅ | ✅ |
| [proyecto-final](proyecto-final/) | IV | Proyecto integrador (semanas 12 y 13): retención de clientes en TelcoRD | ✅ enunciado y rúbrica | — | ✅ plantilla | — |

✅ listo · ⚠️ incompleto · 📄 existe pero no como archivo aparte · — falta

**Desfase con el cronograma oficial.** Lo dado en clase va una semana detrás del cronograma: estructuras de control se dio en la semana 3 (oficial: 2) y funciones en la semana 5 (oficial: 4). Estructuras de datos (oficial: 3) y lectura/exploración de archivos (oficial: 5) no tienen material propio. Para no dejar ese hueco, el Bloque 1 de la semana 6 incluye cargar y diagnosticar un CSV con pandas. Desde la semana 6 el material sigue el cronograma oficial.

**Base de datos del curso.** Desde la semana 8 se trabaja con SQL Server y la base TelcoRD ([`semana-08/datos/crear_base_TelcoRD.sql`](semana-08/datos/crear_base_TelcoRD.sql)). Los resultados de las consultas mostrados en planes y presentaciones se verificaron ejecutando el mismo T-SQL, traducido automáticamente, sobre una copia idéntica de los datos (`herramientas/telcord_sql.py`). Conviene correr el script y las consultas una vez en SSMS antes de la clase.

## Evaluaciones aplicadas

- **Parcial 1:** semanas 1 a 3, 15 preguntas, 10 pts, Moodle (GIFT).
- **Parcial 2:** semanas 3 y 5, 15 preguntas de selección múltiple, 10 pts, Microsoft Teams.

Los archivos de evaluación no se publican aquí (ver `REGLAS.md`, sección 9).
