---
title: "Semana 9: Consultas SQL para análisis de datos"
subtitle: "Programación II para Analistas de Datos · ITLA · Prof. Oliver Díaz Ynoa"
lang: es-DO
---

# Ficha de la sesión

| Elemento | Detalle |
|---|---|
| Módulo | III: Manejo, limpieza y automatización de datasets |
| Semana | 9 de 13 |
| Enfoque | Extracción de información |
| Duración | 3 horas (180 minutos), incluye receso de 10 minutos |
| Prerrequisitos | Base TelcoRD creada y explorada (semana 8) |
| Herramientas | SQL Server y SSMS |
| Metodología | Preguntas de negocio → consulta → lectura del resultado |
| Evaluación de la semana | Práctica Semana 9 (5 pts) + hoja de presentación (0.5 pts) + foro |

# Objetivo de la semana

Que el estudiante **traduzca preguntas de negocio a consultas SQL** que filtran, ordenan, resumen y agrupan datos de varias tablas, y que lea críticamente el resultado.

**Objetivos específicos:**

1. Filtrar filas con `WHERE` combinando `AND`, `OR`, `IN`, `BETWEEN` y `LIKE`.
2. Ordenar resultados con `ORDER BY` y limitarlos con `TOP`.
3. Resumir datos con `COUNT`, `SUM`, `AVG`, `MIN` y `MAX`.
4. Agrupar con `GROUP BY` y filtrar grupos con `HAVING`.
5. Unir tablas con `JOIN` para responder preguntas que necesitan datos de más de una tabla.

**Indicadores de logro:**

- Escribe la consulta que responde "¿qué tipo de plan pierde más clientes?".
- Explica la diferencia entre `WHERE` y `HAVING`.
- Interpreta el resultado en una oración que entendería un gerente.

# Agenda de la clase (3 horas)

| Tiempo | Bloque | Actividad | Técnica |
|---|---|---|---|
| 0:00 – 0:10 | Apertura | Las preguntas del gerente | Pregunta detonante |
| 0:10 – 0:40 | Bloque 1 | Filtrar y ordenar: SELECT, WHERE, ORDER BY | Codificación en vivo |
| 0:40 – 1:05 | Bloque 2 | Funciones agregadas | Codificación en vivo |
| 1:05 – 1:15 | Receso | | |
| 1:15 – 1:45 | Bloque 3 | Agrupaciones: GROUP BY y HAVING | Codificación en vivo + parejas |
| 1:45 – 2:05 | Bloque 4 | Combinar tablas con JOIN | Codificación en vivo |
| 2:05 – 2:45 | Taller guiado | Consultas analíticas para preguntas de negocio | Parejas |
| 2:45 – 3:00 | Cierre | Quiz, ticket de salida, práctica y foro | Evaluación formativa |

# Desarrollo de la clase

## Apertura (10 min): las preguntas del gerente

Proyecta este correo imaginario del gerente comercial:

> *"Para la reunión del lunes necesito saber: cuántos clientes activos tenemos por provincia, cuánto facturamos en junio, qué plan deja más dinero y qué sucursal tiene más facturas sin pagar."*

Pregunta: **¿cuánto tardarían en responder esto en Excel?** Al final de la clase, cada pregunta será una consulta de pocas líneas.

## Bloque 1 (30 min): filtrar y ordenar

La consulta básica responde "qué columnas, de qué tabla, con qué condición y en qué orden".

{{code:s9_where}}

- Las condiciones se combinan con `AND` (todas deben cumplirse) y `OR` (basta una).
- Las fechas se escriben como texto `'AAAA-MM-DD'`.
- SQL Server no distingue mayúsculas en el texto: `'santiago'` y `'Santiago'` encuentran lo mismo.

{{code:s9_between}}

{{code:s9_like}}

| Operador | Uso | Ejemplo |
|---|---|---|
| `BETWEEN a AND b` | Rango, incluye los extremos | `PrecioMensual BETWEEN 1500 AND 3000` |
| `IN (...)` | Uno de varios valores | `Provincia IN ('La Vega', 'Puerto Plata')` |
| `LIKE` | Patrón de texto: `%` = cualquier cosa | `Nombre LIKE 'J%'` |

**Comprueba la comprensión:** ¿qué devuelve `WHERE Nombre LIKE '%Peña'`? (Los nombres que terminan en «Peña».)

> **Nota para el docente:** cuando mezclan `AND` y `OR`, SQL evalúa primero el `AND`. Recomienda usar paréntesis siempre que haya los dos.

## Bloque 2 (25 min): funciones agregadas

Las funciones agregadas convierten muchas filas en un solo número.

{{code:s9_agregadas}}

- `COUNT(*)` cuenta filas; `COUNT(columna)` cuenta solo las que no son `NULL`.
- `AVG` de una columna `INT` hace división entera en SQL Server: por eso se convierte a `DECIMAL` cuando importa.
- `CAST(... AS DECIMAL(10,2))` deja el resultado con dos decimales.

**Comprueba la comprensión:** ¿por qué el promedio de junio (RD$1,882.39) puede ser distinto del de todo el semestre? (Porque solo considera las 100 facturas de junio.)

## Bloque 3 (30 min): GROUP BY y HAVING

`GROUP BY` junta las filas que comparten un valor y calcula la función agregada para cada grupo.

{{code:s9_groupby}}

Ahora con dos tablas y un filtro sobre los grupos:

{{code:s9_having}}

| | `WHERE` | `HAVING` |
|---|---|---|
| Filtra | Filas, antes de agrupar | Grupos, después de agrupar |
| Puede usar funciones agregadas | No | Sí |
| Ejemplo | `WHERE f.Pagada = 0` | `HAVING COUNT(*) >= 10` |

**Actividad en parejas (5 min):** cambien la consulta para ver solo las sucursales con más de RD$20,000 pendientes. (`HAVING SUM(f.Monto) > 20000`.)

> **Nota para el docente:** el error más frecuente es poner en el `SELECT` una columna que no está en el `GROUP BY`. Provócalo a propósito y lee el mensaje con la clase: «Column … is invalid in the select list because it is not contained in either an aggregate function or the GROUP BY clause».

## Bloque 4 (20 min): combinar tablas con JOIN

Las preguntas de negocio casi nunca caben en una sola tabla. El `JOIN` une filas usando las llaves.

{{code:s9_join}}

- `JOIN ... ON` indica qué columna de una tabla corresponde a cuál de la otra: la FK con la PK.
- Los alias (`f`, `c`, `p`) hacen la consulta más corta y evitan ambigüedades.
- `COUNT(DISTINCT f.IdCliente)` cuenta clientes únicos, no facturas.
- El orden lógico de ejecución (FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY) explica por qué se puede ordenar por el alias `Facturado`.

# Taller guiado (40 min): consultas analíticas

**Consigna (en parejas).** Respondan las preguntas del gerente con una consulta cada una y escriban la respuesta en una oración.

1. ¿Cuántos clientes activos hay por provincia?
2. ¿Cuánto se facturó en junio de 2026 y cuál fue la factura promedio?
3. ¿Qué plan deja más dinero en el semestre?
4. ¿Qué sucursales tienen 10 facturas pendientes o más, y por cuánto?
5. ¿Qué tipo de plan pierde más clientes?

**Solución de referencia de la pregunta 5:**

{{code:s9_taller}}

**Lectura del resultado:** uno de cada cuatro clientes prepago se dio de baja (24.39 %), casi el doble que en pospago (12.66 %). Esa es la oración que va en el reporte, no solo la tabla.

# Cierre (15 min)

- **Quiz en Moodle (5 preguntas):** `BETWEEN`, `LIKE`, `COUNT` vs `COUNT(DISTINCT)`, `WHERE` vs `HAVING`, orden de ejecución.
- **Ticket de salida:** "Escribe una pregunta de tu trabajo que se responda con `GROUP BY`."
- **Presentación de la práctica y del foro.**

# Práctica Semana 9 (5 puntos)

Archivo: `practica-semana-09.ipynb`. Se entrega un archivo `.sql` con todas las consultas comentadas, las capturas de los resultados y el PDF con hoja de presentación (0.5 pts).

| # | Ejercicio | Puntos |
|---|---|---|
| 1 | Filtros con WHERE, IN, BETWEEN y LIKE | 0.75 |
| 2 | TOP y ORDER BY: las 10 facturas más altas | 0.5 |
| 3 | Funciones agregadas por período | 0.75 |
| 4 | GROUP BY con dos columnas | 1.0 |
| 5 | HAVING sobre una pregunta de negocio | 1.0 |
| 6 | JOIN de tres tablas con conclusión escrita | 1.0 |

## Rúbrica

| Criterio | Peso | Excelente | Necesita mejorar |
|---|---|---|---|
| Consultas correctas | 45 % | Corren y responden exactamente lo pedido | Errores de sintaxis o resultados incorrectos |
| Interpretación | 30 % | Cada resultado tiene una conclusión clara | Solo tablas, sin explicación |
| Estilo | 25 % | Alias, sangría y comentarios `--` | Consultas en una sola línea, difíciles de leer |

# Foro Semana 9: "La pregunta que me haría mi jefe"

**Aporte (antes del miércoles):** plantea una pregunta de negocio real y la consulta SQL que la respondería (aunque sea sobre tablas inventadas).

**Réplica (dos, antes del domingo):** revisa la consulta de un compañero y propón una mejora: un filtro, un `HAVING` o una forma más clara de presentar el resultado.

# Errores comunes y cómo corregirlos

| Error | Por qué pasa | Cómo corregirlo |
|---|---|---|
| «Column … is invalid in the select list» | Columna en SELECT que no está en GROUP BY | Agregarla al GROUP BY o a una función agregada |
| Promedio sin decimales | `AVG` sobre `INT` hace división entera | `AVG(CAST(col AS DECIMAL(10,2)))` |
| Resultado con filas de más | Falta una condición en el `JOIN` | Revisar que cada `JOIN` tenga su `ON` correcto |
| `WHERE COUNT(*) > 10` da error | Las agregadas no van en WHERE | Usar `HAVING` |
| «Ambiguous column name» | La columna existe en dos tablas | Usar el alias: `c.Provincia` |

# Glosario

- **Función agregada:** resume muchas filas en un valor (`SUM`, `COUNT`, `AVG`, `MIN`, `MAX`).
- **GROUP BY:** agrupa filas que comparten valores para calcular agregadas por grupo.
- **HAVING:** filtra grupos después de agrupar.
- **JOIN:** combina filas de dos tablas según una condición.
- **Alias:** nombre corto para una tabla o columna (`AS`).

# Recursos recomendados

- Microsoft Learn: "SELECT (Transact-SQL)", "GROUP BY (Transact-SQL)" y "Combinaciones (SQL Server)".
- Ejercicios interactivos de SQL: sqlbolt.com (en inglés).
