---
title: "Semana 10: Power Query avanzado y lenguaje M"
subtitle: "Power BI: de cero a analista BI · ITLA · Prof. Oliver Díaz Ynoa"
lang: es-DO
---

# Ficha de la sesión

| Elemento | Detalle |
|---|---|
| Nivel | Nivel 2: Avanzado |
| Semana | 10 de 14 |
| Duración | 3 horas (180 minutos), incluye receso de 10 minutos |
| Herramientas | Power BI Desktop (versión mensual más reciente, instalada desde Microsoft Store) y Power BI Service |
| Datos | Distribuidora Caribeña (datos ficticios de una distribuidora de víveres con 12 sucursales en RD) |
| Ritmo del taller Big Data | No aplica (contenido propio del curso) |
| Metodología | Demostración guiada + práctica en parejas + taller con un caso que atraviesa la clase |
| Evaluación de la semana | Práctica semana 10 (5 pts) + foro |

# Objetivo de la semana

**Objetivo general:** Automatizar la preparación de datos con parámetros, funciones personalizadas y transformaciones avanzadas en lenguaje M.

**Objetivos específicos (Bloom):**

1. *Comprender:* Leer una consulta en el Editor avanzado (let … in) e identificar cada paso.
2. *Aplicar:* Combinar consultas (anexar y combinar) y anular la dinamización de columnas.
3. *Aplicar:* Crear parámetros y funciones personalizadas reutilizables.
4. *Aplicar:* Conectar a una API web con Web.Contents y Json.Document.
5. *Evaluar:* Revisar el plegado de consultas (query folding) y su efecto en el rendimiento.

# Agenda de la clase (3 horas)

| Tiempo | Bloque | Actividad | Técnica |
|---|---|---|---|
| 0:00 – 0:10 | Repaso | Inteligencia de tiempo | Preguntas rápidas |
| 0:10 – 0:35 | 01 · Lenguaje M | let … in, pasos, tipos | Exposición + lectura de código |
| 0:35 – 1:05 | 02 · Combinar y anular dinamización | Anexar, combinar (joins), unpivot | Demostración + práctica |
| 1:05 – 1:30 | 03 · Parámetros y funciones | Rutas parametrizadas, funciones | Demostración |
| 1:30 – 1:40 | Receso |  |  |
| 1:40 – 2:05 | 04 · Web, API y plegado de consultas | Web.Contents, JSON, query folding | Demostración |
| 2:05 – 2:45 | Taller guiado | Preparar los precios de la canasta | Práctica guiada |
| 2:45 – 3:00 | Cierre | Ticket, práctica y foro | Reflexión |

# Desarrollo de la clase

## Bloque 1: El lenguaje M (25 min)

**Anatomía de una consulta M**

```powerquery
let
    Origen = Csv.Document(File.Contents(RutaDatos & "precios_canasta.csv"),
        [Delimiter = ",", Encoding = 65001]),
    Encabezados = Table.PromoteHeaders(Origen),
    Tipos = Table.TransformColumnTypes(Encabezados, {
        {"Semana", type date}, {"PrecioRD", type number}}),
    SoloCibao = Table.SelectRows(Tipos,
        each Text.Contains([Provincia], "Santiago"))
in
    SoloCibao
```

> Cada paso es una variable; in devuelve el último. Inicio › Editor avanzado.

**Comprobación:** ¿Qué diferencia hay entre anexar y combinar?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 2: Combinar y anular dinamización (30 min)

**Anexar vs. combinar**

| Anexar consultas | Combinar consultas |
|---|---|
| Pega tablas una debajo de otra | Une tablas por una clave |
| Mismas columnas | Agrega columnas de otra tabla |
| Ej.: ventas 2025 + ventas 2026 | Ej.: ventas + metas por sucursal |
| Equivale a UNION en SQL | Equivale a JOIN en SQL |

**Anular dinamización (unpivot)**

- **Problema:** un Excel con una columna por mes: Ene, Feb, Mar…
- **Solución:** selecciona las columnas fijas › Anular dinamización de otras columnas.
- **Resultado:** dos columnas: Atributo (mes) y Valor; lista para modelar.
- **Regla:** en un modelo, las fechas van en filas, no en columnas.

**Comprobación:** ¿Para qué sirve un parámetro?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 3: Parámetros y funciones (25 min)

**Función personalizada**

```powerquery
// Consulta: fxLimpiarProvincia
(texto as text) as text =>
let
    Limpio = Text.Proper(Text.Trim(texto)),
    Mapa = [#"D.N." = "Distrito Nacional", #"Sto. Dgo." = "Santo Domingo",
            Stgo = "Santiago", Spm = "San Pedro de Macorís",
            #"San Pedro De Macorís" = "San Pedro de Macorís"],
    Resultado = Record.FieldOrDefault(Mapa, Limpio, Limpio)
in
    Resultado
```

> Agregar columna › Invocar función personalizada › fxLimpiarProvincia([Provincia]).

**Comprobación:** ¿Qué es el plegado de consultas?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 4: Web, API y plegado de consultas (25 min)

**Consumir una API JSON**

```powerquery
let
    Respuesta = Json.Document(
        Web.Contents("https://api.ejemplo.do",
            [RelativePath = "v1/tasas", Query = [moneda = "USD"]])),
    Tabla = Table.FromRecords(Respuesta[datos])
in
    Tabla
```

> Usa RelativePath y Query para que el servicio pueda actualizar la consulta programada.

**Plegado de consultas (query folding)**

- **Qué es:** Power Query traduce los pasos a SQL y los ejecuta en el servidor.
- **Por qué importa:** filtrar 80 millones de filas en el servidor es mucho más rápido.
- **Cómo verlo:** clic derecho en el paso › Ver consulta nativa / indicadores de plegado.
- **Qué lo rompe:** columnas personalizadas complejas, índices y algunos cambios de tipo.

**Comprobación:** ¿Qué diferencia hay entre anexar y combinar?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

# Taller guiado: Preparar los precios de la canasta

**Caso:** Prepara la tabla de hechos del Proyecto Integrador II.

1. Crea el parámetro RutaDatos con la carpeta datos/.
2. Conecta a precios_canasta.csv usando el parámetro (Editor avanzado).
3. Crea la función fxLimpiarProvincia y aplícala a la columna Provincia de ventas_sucias.csv.
4. Crea la dimensión Productos de la canasta con Referencia + Quitar duplicados.
5. Combina con Sucursales para traer la Región.
6. Revisa en qué pasos se mantiene el plegado (si usas una base de datos).

**Resultado esperado:** La tabla final debe tener 18,240 filas (12 provincias × 10 productos × 152 semanas).

# Cierre

- **Preguntas rápidas:** las de la sección «Repaso» de [preguntas.md](preguntas.md).
- **Ticket de salida:** ¿Qué tarea repetitiva vas a automatizar con lo visto hoy?
- **Frase de cierre:** «Automatiza lo repetitivo para dedicar tu tiempo a pensar.» (Principio de productividad)

# Práctica

Ver [practica-semana-10.md](practica-semana-10.md).

# Foro

**Automatizar o repetir.** Describe una tarea de datos que repites cada semana o cada mes (en tu trabajo o tus estudios). ¿Cómo la automatizarías con Power Query (parámetros, carpeta, funciones)?

# Errores comunes

- Una tabla tiene una columna por cada mes. ¿Qué paso aplicas y por qué?
- Una consulta web funciona en Desktop pero falla al actualizar en el servicio. ¿Qué revisarías?
- Lee la consulta M del bloque 01: ¿qué filas devuelve SoloCibao?

# Recursos

- Documentación oficial de Power BI: <https://learn.microsoft.com/power-bi/>
- Ruta de aprendizaje PL-300 en Microsoft Learn
- Datos del curso: carpeta `datos/` del repositorio
