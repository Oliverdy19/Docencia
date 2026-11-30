---
title: "Semana 11: Análisis exploratorio de datos"
subtitle: "Programación II para Analistas de Datos · ITLA · Prof. Oliver Díaz Ynoa"
lang: es-DO
---

# Ficha de la sesión

| Elemento | Detalle |
|---|---|
| Módulo | 4: Análisis y proyecto integrador |
| Semana | 11 de 13 |
| Enfoque | Análisis de datos |
| Duración | 3 horas (180 minutos), incluye receso de 10 minutos |
| Prerrequisitos | Extracción de SQL Server a pandas (semana 10) |
| Herramientas | Python 3, pandas, matplotlib, Jupyter o VS Code; TelcoRD en SQL Server |
| Metodología | EDA guiado en vivo + lectura crítica de resultados |
| Evaluación de la semana | Práctica Semana 11 (5 pts) + hoja de presentación (0.5 pts) + foro |

# Objetivo de la semana

Que el estudiante **realice un análisis exploratorio (EDA) completo** sobre datos extraídos de SQL Server: describa las variables, identifique patrones y tendencias, detecte valores atípicos y **escriba conclusiones prudentes**, distinguiendo lo que los datos muestran de lo que no pueden demostrar.

**Objetivos específicos:**

1. Seguir un ciclo de EDA: pregunta → datos → describir → visualizar → concluir.
2. Calcular e interpretar estadísticas descriptivas (media, mediana, desviación, cuartiles).
3. Elegir el gráfico adecuado: histograma, diagrama de caja, línea de tendencia.
4. Detectar valores atípicos con la regla del rango intercuartílico (IQR).
5. Comparar grupos con `groupby` y `pd.crosstab`.
6. Leer resultados con sentido crítico: tamaño de muestra, escalas de los gráficos, correlación frente a causa.

**Indicadores de logro:**

- Explica por qué la media (RD$1,832.51) es mayor que la mediana (RD$1,584.07) en los montos.
- Identifica la tendencia mensual de la facturación y la describe sin exagerarla.
- Redacta tres conclusiones con evidencia y una limitación.

# Agenda de la clase (3 horas)

| Tiempo | Bloque | Actividad | Técnica |
|---|---|---|---|
| 0:00 – 0:10 | Apertura | "Los datos dicen que…" | Análisis de un titular |
| 0:10 – 0:35 | Bloque 1 | El ciclo del EDA y la extracción | Exposición + codificación en vivo |
| 0:35 – 1:05 | Bloque 2 | Estadísticas descriptivas y distribución | Codificación en vivo |
| 1:05 – 1:15 | Receso | | |
| 1:15 – 1:40 | Bloque 3 | Valores atípicos y tendencias | Codificación en vivo |
| 1:40 – 2:05 | Bloque 4 | Comparar grupos y lectura crítica | Codificación en vivo + discusión |
| 2:05 – 2:45 | Taller guiado | EDA guiado con conclusiones escritas | Parejas |
| 2:45 – 3:00 | Cierre | Quiz, ticket de salida, práctica y foro | Evaluación formativa |

# Desarrollo de la clase

## Apertura (10 min): "los datos dicen que…"

Proyecta un titular inventado: **"La facturación de TelcoRD se dispara en mayo"**, acompañado de un gráfico cuyo eje vertical empieza en RD$180,000. Pregunta: **¿es verdad?**

Luego muestra el mismo gráfico con el eje desde cero. La subida existe, pero de enero a mayo es de un 7 % aproximadamente. Mensaje de la clase: **el análisis exploratorio sirve para descubrir, pero también para no engañarse**.

## Bloque 1 (25 min): el ciclo del EDA

| Paso | Pregunta guía | Herramienta |
|---|---|---|
| 1. Pregunta | ¿Qué quiero saber? | Conversación con el negocio |
| 2. Datos | ¿De dónde salen y qué contienen? | SQL + `read_sql` |
| 3. Describir | ¿Cómo se distribuye cada variable? | `describe`, `value_counts` |
| 4. Visualizar | ¿Qué forma tienen? ¿Hay tendencias? | Histogramas, cajas, líneas |
| 5. Concluir | ¿Qué puedo afirmar y qué no? | Texto con evidencia y limitaciones |

Se extrae una sola tabla "ancha" con lo necesario para el análisis:

{{code:s11_extraer}}

- `parse_dates` convierte las columnas de fecha al leerlas: ya no hace falta `pd.to_datetime` después.
- 619 filas: una por factura. Cada cliente aparece hasta seis veces (enero a junio).

## Bloque 2 (30 min): estadísticas descriptivas y distribución

{{code:s11_describe}}

- **Media vs mediana:** la media (1,832.51) es mayor que la mediana (1,584.07). Unas pocas facturas altas "jalan" la media hacia arriba.
- **Desviación estándar (1,165.19):** los montos varían mucho, porque conviven planes prepago de RD$413 con empresariales de más de RD$5,000.
- **Cuartiles:** el 50 % central de las facturas está entre RD$767 y RD$2,390.84.

{{code:s11_hist}}

**Comprueba la comprensión:** ¿qué medida reportarían como "factura típica" a un gerente: la media o la mediana? (La mediana, porque no la afectan los montos extremos.)

## Bloque 3 (25 min): valores atípicos y tendencias

La **regla del IQR**: es atípico lo que queda por encima de Q3 + 1.5 × (Q3 − Q1).

{{code:s11_boxplot}}

Hay 10 facturas por encima de RD$4,826.59. **Atípico no significa error:** son clientes empresariales con consumo extra. Antes de borrar un atípico, se investiga.

Tendencia mensual:

{{code:s11_tendencia}}

**Lectura crítica:** la facturación sube de enero a mayo (de 183,569.93 a 197,161.65) y baja en junio, cuando también hay menos clientes facturados (100). Seis meses son pocos para hablar de "tendencia" o de "estacionalidad"; se describe lo observado y se señala la limitación.

> **Nota para el docente:** muestra que matplotlib ajusta el eje vertical a los datos. Pide a la clase que agregue `ax.set_ylim(0)` y comparen la impresión que da cada versión.

## Bloque 4 (25 min): comparar grupos y lectura crítica

{{code:s11_crosstab}}

Los clientes con 19 meses o más se dan de baja casi el doble (22.5 %) que los de 0 a 6 meses (12.0 %).

{{code:s11_morosidad}}

Los clientes que se dieron de baja tenían, en promedio, el 21.4 % de sus facturas sin pagar; los activos, el 9.8 %.

**Tres preguntas antes de concluir:**

1. **¿Cuántos son?** Un porcentaje sobre 7 clientes no pesa lo mismo que sobre 79. Siempre se muestra el conteo junto al porcentaje.
2. **¿Cómo está hecho el gráfico?** Un eje que no empieza en cero agranda diferencias pequeñas.
3. **¿Es causa o solo coincidencia?** Que los clientes con facturas impagas se den más de baja **no demuestra** que la deuda cause la baja: puede que ambas cosas respondan a un mal servicio o a una mudanza. El EDA sugiere hipótesis; no las prueba.

# Taller guiado (40 min): EDA con conclusiones escritas

**Consigna (en parejas).** Usando el DataFrame `df` de la clase, respondan la pregunta: **"¿Qué caracteriza a los clientes que se dan de baja?"**

1. Comparen la tasa de baja por provincia, mostrando el número de clientes de cada una.
2. Comparen la mediana del monto de factura de clientes activos y de baja.
3. Hagan un gráfico que apoye su hallazgo más importante (con título, ejes y eje desde cero si son barras).
4. Escriban en un cuadro de Markdown:
   - tres hallazgos, cada uno con su número de evidencia;
   - una limitación del análisis;
   - una recomendación o pregunta para seguir investigando.

**Criterio de calidad:** una conclusión buena dice *qué*, *cuánto* y *con cuántos datos*. Ejemplo: "Los clientes con 19+ meses se dan de baja el 22.5 % de las veces, frente al 12.0 % de los nuevos (40 clientes en el primer grupo)."

# Cierre (15 min)

- **Quiz en Moodle (5 preguntas):** media vs mediana, IQR, elección de gráfico, eje truncado, correlación vs causa.
- **Ticket de salida:** "Escribe una conclusión de la clase de hoy y una razón por la que podría estar equivocada."
- **Presentación de la práctica, del foro y del proyecto final** (ver `proyecto-final/`).

# Práctica Semana 11 (5 puntos)

Archivo: `practica-semana-11.ipynb`. Se entrega el notebook ejecutado con las conclusiones en Markdown y el PDF con hoja de presentación (0.5 pts).

| # | Ejercicio | Puntos |
|---|---|---|
| 1 | Extraer los datos desde SQL Server y describir su estructura | 0.5 |
| 2 | Estadísticas descriptivas del monto y su interpretación | 0.75 |
| 3 | Histograma y diagrama de caja con lectura de la forma | 0.75 |
| 4 | Atípicos con IQR: cuántos y qué son | 0.75 |
| 5 | Tendencia mensual por tipo de plan | 1.0 |
| 6 | Informe de EDA: tres hallazgos, una limitación, una recomendación | 1.25 |

## Rúbrica

| Criterio | Peso | Excelente | Necesita mejorar |
|---|---|---|---|
| Análisis correcto | 35 % | Cálculos y gráficos correctos y pertinentes | Cálculos erróneos o gráficos que no responden la pregunta |
| Lectura crítica | 35 % | Conclusiones con evidencia, conteos y limitaciones | Afirmaciones exageradas o causales sin sustento |
| Comunicación | 30 % | Gráficos rotulados, texto claro para un no técnico | Gráficos sin título o conclusiones confusas |

# Foro Semana 11: "Un gráfico que me engañó"

**Aporte (antes del miércoles):** comparte un gráfico de las noticias, redes o tu trabajo que pueda llevar a una conclusión equivocada. Explica por qué.

**Réplica (dos, antes del domingo):** propón cómo rehacer el gráfico de un compañero para que sea honesto.

# Errores comunes y cómo corregirlos

| Error | Por qué pasa | Cómo corregirlo |
|---|---|---|
| Reportar solo la media | Los atípicos la distorsionan | Reportar también la mediana |
| Borrar atípicos sin investigar | Se confunde atípico con error | Revisar qué son antes de decidir |
| Porcentajes sin conteos | Grupos pequeños parecen importantes | Mostrar `n` junto al porcentaje |
| Barras con eje que no empieza en cero | matplotlib ajusta el eje a los datos | `ax.set_ylim(0)` |
| "X causa Y" | Se confunde relación con causa | Hablar de asociación y proponer cómo comprobarlo |

# Glosario

- **EDA:** análisis exploratorio de datos; describir y visualizar antes de concluir.
- **Mediana:** valor central de los datos ordenados.
- **Desviación estándar:** medida de cuánto se alejan los datos de la media.
- **IQR:** rango intercuartílico, Q3 − Q1.
- **Valor atípico:** observación muy alejada del resto.
- **Correlación:** dos variables que cambian juntas; no implica causa.

# Recursos recomendados

- Documentación de pandas: "Descriptive statistics" y `pandas.crosstab`.
- Galería de matplotlib: histogramas y diagramas de caja.
- Libro gratuito: *Fundamentals of Data Visualization*, Claus O. Wilke (capítulos sobre ejes y proporciones).
