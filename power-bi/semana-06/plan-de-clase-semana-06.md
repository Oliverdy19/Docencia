---
title: "Semana 6: Modelado de datos y primeros pasos en DAX"
subtitle: "Power BI: de cero a analista BI · ITLA · Prof. Oliver Díaz Ynoa"
lang: es-DO
---

# Ficha de la sesión

| Elemento | Detalle |
|---|---|
| Nivel | Nivel 1: Básico–Intermedio |
| Semana | 6 de 14 |
| Duración | 3 horas (180 minutos), incluye receso de 10 minutos |
| Herramientas | Power BI Desktop (versión mensual más reciente, instalada desde Microsoft Store) y Power BI Service |
| Datos | Distribuidora Caribeña (datos ficticios de una distribuidora de víveres con 12 sucursales en RD) |
| Ritmo del taller Big Data | No aplica (contenido propio del curso) |
| Metodología | Demostración guiada + práctica en parejas + taller con un caso que atraviesa la clase |
| Evaluación de la semana | Práctica semana 6 (5 pts) + foro |

# Objetivo de la semana

**Objetivo general:** Diseñar un modelo de datos en esquema estrella y crear las primeras columnas calculadas y medidas con DAX.

**Objetivos específicos (Bloom):**

1. *Comprender:* Distinguir tablas de hechos y de dimensiones y explicar el esquema estrella.
2. *Aplicar:* Crear y editar relaciones indicando cardinalidad y dirección del filtro.
3. *Crear:* Construir una tabla calendario con DAX y marcarla como tabla de fechas.
4. *Analizar:* Diferenciar columnas calculadas de medidas y elegir la adecuada.
5. *Aplicar:* Escribir medidas básicas con SUM, AVERAGE, COUNTROWS, DISTINCTCOUNT y DIVIDE.

# Agenda de la clase (3 horas)

| Tiempo | Bloque | Actividad | Técnica |
|---|---|---|---|
| 0:00 – 0:10 | Repaso | Diseño de informes | Preguntas rápidas |
| 0:10 – 0:40 | 01 · Esquema estrella | Hechos, dimensiones, claves | Exposición + dibujo en pizarra |
| 0:40 – 1:05 | 02 · Relaciones | Cardinalidad, dirección del filtro, relaciones activas e inactivas | Demostración |
| 1:05 – 1:30 | 03 · Tabla calendario | CALENDAR, ADDCOLUMNS, marcar como tabla de fechas | Demostración + práctica |
| 1:30 – 1:40 | Receso |  |  |
| 1:40 – 2:15 | 04 · Columnas calculadas vs. medidas | Contexto de fila y de filtro (introducción) | Demostración + práctica |
| 2:15 – 2:45 | Taller guiado | Modelo estrella de la Distribuidora y medidas base | Práctica guiada |
| 2:45 – 3:00 | Cierre | Ticket, práctica y foro | Reflexión |

# Desarrollo de la clase

## Bloque 1: Esquema estrella (30 min)

**El modelo de la Distribuidora Caribeña:** Ventas (hechos) en el centro, relacionada 1:* con Calendario, Productos, Clientes, Sucursales y Vendedores.

> Ventas es la tabla de hechos (qué pasó); las demás son dimensiones (quién, qué, dónde, cuándo).

**Hechos vs. dimensiones**

| Tabla de hechos | Tabla de dimensión |
|---|---|
| Eventos o transacciones | Describe los hechos |
| Muchas filas, pocas columnas | Pocas filas, muchas columnas |
| Números: cantidad, total, ITBIS | Texto: nombre, categoría, provincia |
| Claves de las dimensiones | Una clave única por fila |

**Comprobación:** ¿Qué es una tabla de hechos?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 2: Relaciones (25 min)

**Cardinalidad y dirección**

| Concepto | Qué significa | Recomendación |
|---|---|---|
| Uno a varios (1:*) | Un producto aparece en muchas ventas | La relación normal en un esquema estrella |
| Uno a uno (1:1) | Una fila corresponde a una sola fila | Casi siempre conviene unir las tablas |
| Varios a varios (*:*) | Claves repetidas en ambos lados | Lo veremos con tablas puente en la semana 11 |
| Filtro único | La dimensión filtra a los hechos | Usar por defecto |
| Filtro bidireccional | Los hechos también filtran a la dimensión | Evitar salvo casos justificados |

> Desactiva Archivo › Opciones › Carga de datos › Detectar automáticamente relaciones si prefieres crearlas tú.

**Comprobación:** ¿Qué hace la función DIVIDE?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 3: Tabla calendario (25 min)

**Tabla calendario con DAX**

```dax
Calendario =
ADDCOLUMNS (
    CALENDAR ( DATE ( 2024, 1, 1 ), DATE ( 2026, 12, 31 ) ),
    "Año", YEAR ( [Date] ),
    "NumMes", MONTH ( [Date] ),
    "Mes", FORMAT ( [Date], "mmm" ),
    "Trimestre", "T" & QUARTER ( [Date] ),
    "DiaSemana", FORMAT ( [Date], "dddd" )
)
```

> Luego: Herramientas de tabla › Marcar como tabla de fechas. Ordena Mes por NumMes.

**Comprobación:** ¿Para qué se marca una tabla como tabla de fechas?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 4: Columnas calculadas vs. medidas (35 min)

**¿Columna o medida?**

| Columna calculada | Medida |
|---|---|
| Se calcula fila por fila al actualizar | Se calcula al momento según los filtros |
| Ocupa memoria en el modelo | No ocupa memoria por fila |
| Sirve para filtrar, agrupar o segmentar | Sirve para valores en los visuales |
| Ej.: Margen unitario = Precio − Costo | Ej.: Total Ventas = SUM(Ventas[Total]) |

**Medidas base**

```dax
Total Ventas = SUM ( Ventas[Total] )

Ventas sin ITBIS = SUM ( Ventas[Subtotal] )

Cantidad Facturas = COUNTROWS ( Ventas )

Clientes Activos = DISTINCTCOUNT ( Ventas[ClienteID] )

Ticket Promedio = DIVIDE ( [Total Ventas], [Cantidad Facturas] )
```

> Usa DIVIDE en lugar de «/»: devuelve vacío cuando el denominador es cero.

**Comprobación:** ¿Qué es una tabla de hechos?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

# Taller guiado: Modelo estrella y medidas base

**Caso:** Convierte las hojas del Excel en un modelo profesional.

1. Vista Modelo: relaciona Ventas con Productos, Clientes, Sucursales y Vendedores (1:*, filtro único).
2. Crea la tabla Calendario con DAX y relaciona Calendario[Date] con Ventas[Fecha].
3. Marca Calendario como tabla de fechas y ordena Mes por NumMes.
4. Crea una tabla vacía «_Medidas» y guarda ahí todas las medidas.
5. Crea las 5 medidas base y aplica formato RD$.
6. Oculta en la vista de informe las claves de la tabla Ventas (ProductoID, ClienteID…).

**Resultado esperado:** Ticket Promedio de todo el período ≈ RD$3,983 (102.25 M / 25,670 facturas).

# Cierre

- **Preguntas rápidas:** las de la sección «Repaso» de [preguntas.md](preguntas.md).
- **Ticket de salida:** Dibuja (en papel) el esquema estrella de un negocio que conozcas.
- **Frase de cierre:** «Todos los modelos son incorrectos, pero algunos son útiles.» (George E. P. Box)

# Práctica

Ver [practica-semana-06.md](practica-semana-06.md).

# Foro

**¿Por qué un modelo estrella?.** Un compañero de trabajo une todas las tablas en una sola hoja gigante de Excel antes de cargarla. Explícale, con un ejemplo de la Distribuidora, dos problemas de esa práctica y cómo los resuelve el esquema estrella.

# Errores comunes

- Una medida devuelve el mismo total en todas las filas de una matriz por provincia. ¿Qué relación puede faltar?
- ¿Qué pasa si la tabla Productos tiene dos filas con el mismo ProductoID?
- Margen unitario: ¿columna o medida? ¿Y margen total del mes?

# Recursos

- Documentación oficial de Power BI: <https://learn.microsoft.com/power-bi/>
- Ruta de aprendizaje PL-300 en Microsoft Learn
- Datos del curso: carpeta `datos/` del repositorio
