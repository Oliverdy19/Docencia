---
title: "Semana 7: DAX esencial y Proyecto Integrador I"
subtitle: "Power BI: de cero a analista BI · ITLA · Prof. Oliver Díaz Ynoa"
lang: es-DO
---

# Ficha de la sesión

| Elemento | Detalle |
|---|---|
| Nivel | Nivel 1: Básico–Intermedio |
| Semana | 7 de 14 |
| Duración | 3 horas (180 minutos), incluye receso de 10 minutos |
| Herramientas | Power BI Desktop (versión mensual más reciente, instalada desde Microsoft Store) y Power BI Service |
| Datos | Distribuidora Caribeña (datos ficticios de una distribuidora de víveres con 12 sucursales en RD) |
| Ritmo del taller Big Data | No aplica (contenido propio del curso) |
| Metodología | Demostración guiada + práctica en parejas + taller con un caso que atraviesa la clase |
| Evaluación de la semana | Proyecto Integrador I (10 pts) + foro |

# Objetivo de la semana

**Objetivo general:** Usar CALCULATE y funciones de agregación para responder preguntas de negocio y presentar el Proyecto Integrador I.

**Objetivos específicos (Bloom):**

1. *Comprender:* Explicar el contexto de filtro y cómo lo modifica CALCULATE.
2. *Aplicar:* Crear medidas con CALCULATE y filtros simples (categoría, canal, año).
3. *Aplicar:* Calcular porcentajes del total con ALL o REMOVEFILTERS.
4. *Aplicar:* Usar funciones lógicas (IF, SWITCH) para clasificar resultados.
5. *Crear:* Presentar un tablero comercial completo y defender sus hallazgos (Proyecto Integrador I).

# Agenda de la clase (3 horas)

| Tiempo | Bloque | Actividad | Técnica |
|---|---|---|---|
| 0:00 – 0:10 | Repaso | Modelo estrella y medidas base | Preguntas rápidas |
| 0:10 – 0:40 | 01 · Contexto de filtro y CALCULATE | Cómo se evalúa una medida | Exposición + ejemplos |
| 0:40 – 1:05 | 02 · Porcentajes y comparaciones | ALL, REMOVEFILTERS, % del total | Demostración + práctica |
| 1:05 – 1:20 | 03 · Lógica en DAX | IF, SWITCH, semáforos | Demostración |
| 1:20 – 1:30 | Receso |  |  |
| 1:30 – 2:45 | Proyecto Integrador I | Presentaciones de 7 minutos por equipo | Exposición y retroalimentación |
| 2:45 – 3:00 | Cierre del Nivel 1 | Autoevaluación y encuesta | Reflexión |

# Desarrollo de la clase

## Bloque 1: Contexto de filtro y CALCULATE (30 min)

**¿Cómo se calcula una medida?**

- **Contexto de filtro:** los filtros que llegan de filas, columnas, segmentaciones y filtros del panel.
- **Ejemplo:** en la fila «Bebidas» de una matriz, [Total Ventas] solo suma las ventas de bebidas.
- **CALCULATE:** evalúa una expresión cambiando el contexto de filtro.
- **Sintaxis:** CALCULATE ( expresión, filtro1, filtro2, … ).

**CALCULATE en acción**

```dax
Ventas Víveres =
CALCULATE ( [Total Ventas], Productos[Categoria] = "Víveres" )

Ventas WhatsApp 2026 =
CALCULATE (
    [Total Ventas],
    Ventas[Canal] = "WhatsApp",
    Calendario[Año] = 2026
)
```

> Los filtros de CALCULATE reemplazan los filtros existentes sobre esa misma columna.

**Comprobación:** ¿Qué hace CALCULATE?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 2: Porcentajes y comparaciones (25 min)

**Porcentaje del total**

```dax
Ventas Todas Categorías =
CALCULATE ( [Total Ventas], REMOVEFILTERS ( Productos[Categoria] ) )

% Participación =
DIVIDE ( [Total Ventas], [Ventas Todas Categorías] )

Cumplimiento Meta =
DIVIDE ( [Ventas sin ITBIS], SUM ( Metas[Meta] ) )
```

> REMOVEFILTERS (o ALL) quita el filtro de la categoría para obtener el denominador.

**Comprobación:** ¿Qué diferencia hay entre ALL y REMOVEFILTERS?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 3: Lógica en DAX (15 min)

**Clasificar con SWITCH**

```dax
Estado Meta =
SWITCH (
    TRUE (),
    [Cumplimiento Meta] >= 1, "✅ Cumplida",
    [Cumplimiento Meta] >= 0.9, "⚠️ Cerca",
    "❌ Por debajo"
)
```

> SWITCH(TRUE(), …) evalúa las condiciones en orden y devuelve la primera que se cumple.

**Comprobación:** ¿Para qué sirve SWITCH(TRUE(), …)?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 4: Proyecto Integrador I

**Presentación del Proyecto Integrador I**

- **Tiempo:** 7 minutos por equipo + 3 minutos de preguntas.
- **Estructura:** pregunta de negocio → datos y limpieza → modelo → hallazgos → recomendación.
- **Demostración:** el tablero en vivo: segmentaciones, obtener detalles e interacciones.
- **Evaluación:** rúbrica publicada en el aula (10 puntos, 1er parcial).

**Comprobación:** ¿Qué hace CALCULATE?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

# Taller guiado: Medidas de negocio

**Caso:** Antes de las presentaciones, agrega a tu modelo las medidas que la gerencia pidió.

1. Crea Ventas Víveres y Ventas WhatsApp 2026.
2. Crea % Participación y úsalo en una matriz por Categoría.
3. Relaciona Metas con Sucursales y con Calendario (por FechaMeta).
4. Crea Cumplimiento Meta y Estado Meta.
5. Muestra Estado Meta en una tabla por Sucursal con formato condicional.

**Resultado esperado:** Víveres aporta alrededor del 46 % de las ventas sin ITBIS del período.

# Proyecto Integrador I · Tablero comercial de la Distribuidora Caribeña

Ver [la guía del proyecto](../proyectos-integradores/proyecto-integrador-1.md). Orden de presentación por sorteo; cada equipo entrega el .pbix antes de la clase.

# Cierre

- **Preguntas rápidas:** las de la sección «Repaso» de [preguntas.md](preguntas.md).
- **Ticket de salida:** Autoevaluación: del 1 al 5, ¿cuánto dominas Power Query, modelado, visualización y DAX?
- **Frase de cierre:** «No es lo que miras lo que importa, es lo que ves.» (Henry David Thoreau)

# Foro

**Lecciones del Proyecto Integrador I.** ¿Qué fue lo más difícil de tu proyecto (datos, modelo, DAX o diseño) y cómo lo resolviste? ¿Qué harías distinto?

# Errores comunes

- Una medida % Participación muestra 100 % en todas las filas. ¿Qué error tiene?
- Ventas Víveres muestra el mismo valor en la fila Bebidas. ¿Por qué?
- ¿Qué devuelve DIVIDE(10, 0)?

# Recursos

- Documentación oficial de Power BI: <https://learn.microsoft.com/power-bi/>
- Ruta de aprendizaje PL-300 en Microsoft Learn
- Datos del curso: carpeta `datos/` del repositorio
