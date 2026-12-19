---
title: "Semana 8: DAX avanzado: contextos, iteradores y variables"
subtitle: "Power BI: de cero a analista BI · ITLA · Prof. Oliver Díaz Ynoa"
lang: es-DO
---

# Ficha de la sesión

| Elemento | Detalle |
|---|---|
| Nivel | Nivel 2: Avanzado |
| Semana | 8 de 14 |
| Duración | 3 horas (180 minutos), incluye receso de 10 minutos |
| Herramientas | Power BI Desktop (versión mensual más reciente, instalada desde Microsoft Store) y Power BI Service |
| Datos | Distribuidora Caribeña (datos ficticios de una distribuidora de víveres con 12 sucursales en RD) |
| Ritmo del taller Big Data | No aplica (contenido propio del curso) |
| Metodología | Demostración guiada + práctica en parejas + taller con un caso que atraviesa la clase |
| Evaluación de la semana | Práctica semana 8 (5 pts) + foro |

# Objetivo de la semana

**Objetivo general:** Escribir medidas avanzadas dominando el contexto de fila, el contexto de filtro, la transición de contexto, los iteradores y las variables.

**Objetivos específicos (Bloom):**

1. *Analizar:* Explicar la diferencia entre contexto de fila y contexto de filtro y la transición de contexto.
2. *Aplicar:* Usar iteradores (SUMX, AVERAGEX, MAXX, RANKX) sobre tablas y expresiones.
3. *Aplicar:* Combinar CALCULATE con FILTER, ALL, ALLEXCEPT, KEEPFILTERS y VALUES.
4. *Aplicar:* Escribir medidas legibles con VAR y RETURN.
5. *Evaluar:* Comprobar medidas con la vista Consulta DAX (EVALUATE, SUMMARIZECOLUMNS).

# Agenda de la clase (3 horas)

| Tiempo | Bloque | Actividad | Técnica |
|---|---|---|---|
| 0:00 – 0:10 | Bienvenida al Nivel 2 | Resultados del Nivel 1 y ruta avanzada | Exposición |
| 0:10 – 0:40 | 01 · Contextos | Fila, filtro y transición de contexto | Exposición + ejemplos |
| 0:40 – 1:10 | 02 · Iteradores | SUMX, AVERAGEX, RANKX | Demostración + práctica |
| 1:10 – 1:30 | 03 · CALCULATE avanzado | FILTER, ALLEXCEPT, KEEPFILTERS | Demostración |
| 1:30 – 1:40 | Receso |  |  |
| 1:40 – 2:05 | 04 · Variables y vista Consulta DAX | VAR/RETURN, EVALUATE | Demostración |
| 2:05 – 2:45 | Taller guiado | Ranking de vendedores y margen real | Práctica guiada |
| 2:45 – 3:00 | Cierre | Ticket, práctica y foro | Reflexión |

# Desarrollo de la clase

## Bloque 1: Contextos en DAX (30 min)

**Contexto de fila vs. contexto de filtro**

| Contexto de fila | Contexto de filtro |
|---|---|
| Existe en columnas calculadas e iteradores | Existe en medidas dentro de un visual |
| «Estoy en esta fila» | «Estos son los datos visibles» |
| No filtra el modelo por sí solo | Lo cambia CALCULATE |
| Ej.: Ventas[Cantidad] * Ventas[PrecioUnitario] | Ej.: la fila «Santiago» de una tabla |

**Transición de contexto**

- **Qué es:** CALCULATE convierte el contexto de fila en un contexto de filtro equivalente.
- **Cuándo ocurre:** al usar CALCULATE o al llamar una medida dentro de un iterador.
- **Ejemplo:** SUMX(Clientes, [Total Ventas]) calcula el total de cada cliente y luego suma.
- **Cuidado:** en tablas grandes puede ser costoso; úsalo con intención.

**Comprobación:** ¿Qué es la transición de contexto?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 2: Iteradores (30 min)

**Iteradores X**

```dax
Margen Real =
SUMX (
    Ventas,
    Ventas[Cantidad] * ( Ventas[PrecioUnitario] - RELATED ( Productos[Costo] ) )
)

Venta Promedio por Cliente =
AVERAGEX ( VALUES ( Ventas[ClienteID] ), [Total Ventas] )

Ranking Vendedor =
RANKX ( ALL ( Vendedores[Vendedor] ), [Total Ventas], , DESC, DENSE )
```

> RELATED trae un valor de la dimensión (lado «uno») dentro del contexto de fila.

**Comprobación:** ¿Para qué sirve RELATED?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 3: CALCULATE avanzado (20 min)

**Modificadores de filtro**

| Función | Qué hace | Ejemplo |
|---|---|---|
| FILTER | Devuelve las filas que cumplen una condición | FILTER(Clientes, [Total Ventas] > 500000) |
| ALL / REMOVEFILTERS | Quita filtros de una tabla o columna | % del total general |
| ALLEXCEPT | Quita todos los filtros excepto los indicados | Total de la región aunque se filtre la provincia |
| KEEPFILTERS | Agrega el filtro sin reemplazar el existente | Intersección con la segmentación |
| VALUES | Lista de valores visibles | Iterar los clientes visibles |

> Prefiere filtros de columna (Tabla[Col] = valor) antes que FILTER sobre tablas completas.

**Comprobación:** ¿Qué ventaja tienen las variables?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 4: Variables y vista Consulta DAX (25 min)

**Variables: más claro y más rápido**

```dax
Crecimiento vs Año Anterior =
VAR VentasActual = [Total Ventas]
VAR VentasAnterior =
    CALCULATE ( [Total Ventas], SAMEPERIODLASTYEAR ( Calendario[Date] ) )
RETURN
    DIVIDE ( VentasActual - VentasAnterior, VentasAnterior )
```

> Cada VAR se calcula una sola vez y hace la fórmula fácil de leer y depurar.

**Probar medidas en la vista Consulta DAX**

```dax
EVALUATE
SUMMARIZECOLUMNS (
    Calendario[Año],
    Productos[Categoria],
    "Ventas", [Total Ventas],
    "Margen", [Margen Real]
)
ORDER BY Calendario[Año], [Ventas] DESC
```

> La vista Consulta DAX devuelve una tabla: ideal para validar números antes de diseñar.

**Comprobación:** ¿Qué es la transición de contexto?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

# Taller guiado: Ranking de vendedores y margen real

**Caso:** La gerencia quiere premiar a los 5 mejores vendedores por margen, no por ventas.

1. Crea Margen Real con SUMX y RELATED.
2. Crea Margen % = DIVIDE([Margen Real], [Ventas sin ITBIS]).
3. Crea Ranking Margen con RANKX sobre ALL(Vendedores[Vendedor]).
4. Tabla: Vendedor, Sucursal, Total Ventas, Margen Real, Ranking Margen; filtro Top 5.
5. Valida los resultados en la vista Consulta DAX con SUMMARIZECOLUMNS.

**Resultado esperado:** El ranking por margen no coincide exactamente con el ranking por ventas: ese es el hallazgo.

# Cierre

- **Preguntas rápidas:** las de la sección «Repaso» de [preguntas.md](preguntas.md).
- **Ticket de salida:** ¿Qué función DAX de hoy te costó más entender?
- **Frase de cierre:** «La simplicidad es la máxima sofisticación.» (Leonardo da Vinci)

# Práctica

Ver [practica-semana-08.md](practica-semana-08.md).

# Foro

**¿Por qué SUMX y no SUM?.** Explica con un ejemplo de la Distribuidora un caso donde SUM da un resultado incorrecto y SUMX lo corrige. Incluye la fórmula.

# Errores comunes

- SUMX(Ventas, Ventas[Cantidad] * Ventas[PrecioUnitario]) vs. SUM(Cantidad) * SUM(Precio): ¿cuál es correcta y por qué?
- RANKX devuelve 1 en todas las filas. ¿Qué olvidaste?
- ¿Qué diferencia hay entre FILTER(ALL(Productos), …) y KEEPFILTERS(…)?

# Recursos

- Documentación oficial de Power BI: <https://learn.microsoft.com/power-bi/>
- Ruta de aprendizaje PL-300 en Microsoft Learn
- Datos del curso: carpeta `datos/` del repositorio
