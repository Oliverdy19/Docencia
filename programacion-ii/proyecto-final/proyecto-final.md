---
title: "Proyecto final integrador"
subtitle: "Programación II para Analistas de Datos · ITLA · Prof. Oliver Díaz Ynoa"
lang: es-DO
---

# Ficha del proyecto

| Elemento | Detalle |
|---|---|
| Módulo | 4: Análisis y proyecto integrador |
| Semanas | Se presenta en la semana 11, se desarrolla en la semana 12 y se presenta en la semana 13 |
| Modalidad | Equipos de 2 o 3 estudiantes |
| Caso base | **Retención de clientes en TelcoRD** (base de datos de la semana 8) |
| Alternativa | Un caso propio con datos reales o públicos, aprobado por el docente antes de la semana 12 |
| Herramientas | SQL Server, SSMS, Python 3, pandas, matplotlib, VS Code o Jupyter |
| Entregables | Repositorio o carpeta con código, informe ejecutivo (PDF) y presentación de 10 minutos |

# Propósito

El proyecto integra todo el curso en un solo trabajo: **plantear una pregunta de negocio, extraer los datos con SQL, prepararlos y analizarlos con Python, automatizar el proceso y comunicar conclusiones honestas** a alguien que toma decisiones.

| Semana del curso | Lo que aporta al proyecto |
|---|---|
| 1 a 4 | Programación en Python: funciones, estructuras de datos, archivos |
| 5 y 6 | pandas: carga, limpieza y transformación |
| 7 | Automatización: script con `main()`, funciones y log |
| 8 y 9 | Modelo relacional y consultas SQL para análisis |
| 10 | Integración Python–SQL: `read_sql`, parámetros, pipeline |
| 11 | Análisis exploratorio y lectura crítica |

# El caso: retención de clientes en TelcoRD

TelcoRD perdió en el primer semestre de 2026 a varios de sus clientes. La gerencia comercial quiere entender **quiénes se van, por qué podrían irse y dónde actuar primero**, y necesita un reporte que se pueda repetir cada mes sin hacerlo a mano.

El equipo debe responder la **pregunta central** y al menos **tres preguntas de apoyo** elegidas de esta lista (o propuestas por el equipo):

**Pregunta central:** ¿Qué perfil tienen los clientes que se dan de baja y qué acciones concretas recomendarían para reducir las bajas?

**Preguntas de apoyo sugeridas:**

1. ¿La tasa de baja es distinta según el tipo de plan, el plan o la provincia?
2. ¿Influye la antigüedad del cliente?
3. ¿Los clientes que se van tenían más facturas impagas antes de irse?
4. ¿Qué sucursales concentran más bajas y más morosidad? ¿Coinciden?
5. ¿Cuánto ingreso mensual representan los clientes perdidos?
6. ¿Hay clientes activos con un perfil parecido al de los que se fueron (clientes en riesgo)?

Los datos están en la base `TelcoRD` (script `semana-08/datos/crear_base_TelcoRD.sql`). El equipo puede **agregar tablas o columnas** (por ejemplo, una tabla de reclamos simulada) si lo justifica y documenta.

**Caso propio (opcional).** Un equipo puede trabajar con datos de su empresa (anonimizados), de un negocio familiar o de una fuente pública (ONE, Banco Central, datos abiertos del gobierno dominicano). Debe cargarlos en SQL Server en al menos dos tablas relacionadas y enviar la propuesta al docente por correo antes de la clase de la semana 12.

# Fases del proyecto

## Fase 1: definir el problema (semana 11)

- Formen el equipo y elijan el caso.
- Escriban la pregunta central, las preguntas de apoyo y **quién** usará el resultado (el gerente comercial, el supervisor de sucursal…).
- Definan qué significa "éxito": qué número o hallazgo ayudaría a decidir.

**Producto:** una ficha de una página con las preguntas, el usuario del análisis y las tablas que van a usar. Se sube al foro del proyecto.

## Fase 2: datos con SQL (semana 12, primera parte)

- Exploren el esquema y documenten las tablas usadas (columnas, llaves, relaciones).
- Escriban las consultas que responden las preguntas de apoyo que se pueden contestar solo con SQL (`GROUP BY`, `HAVING`, `JOIN`).
- Escriban la consulta de extracción que alimentará el análisis en Python.

**Producto:** `consultas.sql` comentado, con una conclusión en comentario debajo de cada consulta.

## Fase 3: preparación y análisis con Python (semana 12, segunda parte)

- Extraigan los datos con `pd.read_sql` y consultas parametrizadas.
- Validen y preparen: tipos, nulos, duplicados, columnas derivadas (antigüedad, % de facturas impagas…).
- Realicen el análisis exploratorio: estadísticas, comparaciones entre grupos y al menos **tres gráficos** que respondan preguntas.

**Producto:** `analisis.ipynb` ejecutado de principio a fin, con Markdown que explique cada paso.

## Fase 4: automatización (semana 12, tarea)

- Pasen el flujo a un script `reporte_retencion.py` con funciones `extraer`, `preparar`, `analizar` y `reportar`, y un `main()`.
- El script recibe el período a analizar, genera un Excel con las tablas resumen y las imágenes de los gráficos, y escribe un log.

**Producto:** el script y una ejecución de ejemplo (carpeta `salida/` y `proceso.log`).

## Fase 5: comunicar (semana 13)

- **Informe ejecutivo** (PDF, máximo 4 páginas, más la hoja de presentación): contexto, preguntas, método en un párrafo, hallazgos con evidencia, recomendaciones, limitaciones y próximos pasos.
- **Presentación oral** de 10 minutos más 5 de preguntas. Todos los integrantes presentan.

# Entregables y fechas

| Entregable | Contenido | Fecha |
|---|---|---|
| Ficha del proyecto | Pregunta central, preguntas de apoyo, usuario, tablas | Domingo de la semana 11 |
| Avance | `consultas.sql` y el notebook con la extracción y la preparación | Domingo de la semana 12 |
| Entrega final | Carpeta o repositorio completo + informe ejecutivo en PDF | Antes de la clase de la semana 13 |
| Presentación | 10 minutos + 5 de preguntas | Clase de la semana 13 |

**Estructura de la carpeta entregada:**

```text
proyecto-retencion-equipoX/
├── README.md              ← integrantes, cómo ejecutar, qué contiene
├── sql/
│   └── consultas.sql
├── notebooks/
│   └── analisis.ipynb
├── reporte_retencion.py
├── salida/                ← Excel e imágenes generados por el script
├── proceso.log
└── informe-ejecutivo.pdf
```

# Rúbrica de evaluación

| Criterio | Peso | Excelente (100 %) | Aceptable (70 %) | Insuficiente (40 %) |
|---|---|---|---|---|
| Planteamiento del problema | 10 % | Pregunta clara, usuario definido y criterio de éxito | Pregunta clara pero sin usuario o sin criterio | Pregunta vaga o que no se responde con los datos |
| SQL | 20 % | Consultas correctas con JOIN, GROUP BY y HAVING, comentadas y con conclusión | Consultas correctas pero sin conclusiones o con errores menores | Consultas con errores o que no responden lo planteado |
| Preparación y análisis en Python | 25 % | Datos validados, variables derivadas pertinentes, EDA completo y gráficos que responden preguntas | Análisis correcto pero incompleto o con gráficos poco claros | Errores de cálculo, notebook que no corre |
| Automatización | 15 % | Script con funciones, `main()`, parámetros, log y salida reproducible | Script funcional pero poco modular o sin log | Solo notebook, nada automatizado |
| Lectura crítica y conclusiones | 20 % | Hallazgos con evidencia y conteos, limitaciones explícitas, recomendaciones accionables | Hallazgos correctos pero sin limitaciones o recomendaciones genéricas | Conclusiones exageradas o sin sustento |
| Presentación oral | 10 % | Clara, a tiempo, todos participan y responden con dominio | Clara pero excede el tiempo o participación desigual | Desorganizada o lectura de diapositivas |

**Penalizaciones:** entrega tardía, −10 % por día; código que no ejecuta, el criterio correspondiente se evalúa como insuficiente; conclusiones copiadas de otro equipo, cero en el proyecto.

# Recomendaciones para el equipo

- Empiecen por la pregunta, no por los gráficos. Cada gráfico debe responder algo.
- Muestren siempre el **número de clientes** junto a cada porcentaje: hay grupos pequeños.
- Una relación no es una causa. Escriban "se asocia con", no "provoca".
- Repartan el trabajo por fases, pero todos deben entender todo: en la presentación cualquiera puede recibir cualquier pregunta.
- Usen la plantilla `plantilla-proyecto.ipynb` como punto de partida.

# Calendario de trabajo sugerido

| Semana | En clase | Fuera de clase |
|---|---|---|
| 11 | Presentación del proyecto y formación de equipos | Ficha del proyecto |
| 12 | Asesoría por equipos: SQL y preparación de datos | Análisis, script y avance |
| 13 | Presentaciones finales | Informe ejecutivo |
