---
title: "Semana 11: Modelado avanzado y rendimiento"
subtitle: "Power BI: de cero a analista BI · ITLA · Prof. Oliver Díaz Ynoa"
lang: es-DO
---

# Ficha de la sesión

| Elemento | Detalle |
|---|---|
| Nivel | Nivel 2: Avanzado |
| Semana | 11 de 14 |
| Duración | 3 horas (180 minutos), incluye receso de 10 minutos |
| Herramientas | Power BI Desktop (versión mensual más reciente, instalada desde Microsoft Store) y Power BI Service |
| Datos | Distribuidora Caribeña (datos ficticios de una distribuidora de víveres con 12 sucursales en RD) |
| Ritmo del taller Big Data | No aplica (contenido propio del curso) |
| Metodología | Demostración guiada + práctica en parejas + taller con un caso que atraviesa la clase |
| Evaluación de la semana | 2do parcial: examen práctico (10 pts) + foro |

# Objetivo de la semana

**Objetivo general:** Resolver relaciones complejas y optimizar el rendimiento del modelo y de las medidas.

**Objetivos específicos (Bloom):**

1. *Aplicar:* Resolver relaciones varios a varios con tablas puente.
2. *Aplicar:* Usar relaciones inactivas con USERELATIONSHIP y dimensiones de rol.
3. *Aplicar:* Crear parámetros de campo y grupos de cálculo para informes flexibles.
4. *Analizar:* Medir el rendimiento con el Analizador de rendimiento y la vista Consulta DAX.
5. *Evaluar:* Aplicar buenas prácticas para reducir el tamaño del modelo.

# Agenda de la clase (3 horas)

| Tiempo | Bloque | Actividad | Técnica |
|---|---|---|---|
| 0:00 – 0:10 | Repaso | Power Query avanzado | Preguntas rápidas |
| 0:10 – 0:35 | 01 · Varios a varios y tablas puente | Vendedores ↔ sucursales | Exposición + demostración |
| 0:35 – 0:55 | 02 · Relaciones inactivas | USERELATIONSHIP, dimensiones de rol | Demostración |
| 0:55 – 1:20 | 03 · Parámetros de campo y grupos de cálculo | Informes flexibles | Demostración |
| 1:20 – 1:30 | Receso |  |  |
| 1:30 – 1:55 | 04 · Rendimiento | Analizador de rendimiento, tamaño del modelo | Demostración + práctica |
| 1:55 – 2:45 | 2do parcial | Examen práctico (DAX, tiempo, Power Query) | Evaluación |
| 2:45 – 3:00 | Cierre | Ticket y foro | Reflexión |

# Desarrollo de la clase

## Bloque 1: Varios a varios y tablas puente (25 min)

**Tabla puente:** Vendedores (1) → VendedorSucursal (puente *) → Sucursales (1) → Ventas (*)

> Una vendedora que cubre dos sucursales: la tabla puente guarda cada combinación una sola vez.

**Cuándo aparece un varios a varios**

- **Ejemplo 1:** vendedores que atienden varias sucursales.
- **Ejemplo 2:** metas por categoría y mes, pero ventas por producto y día (distinto grano).
- **Opción A:** tabla puente con relaciones 1:* hacia ambos lados.
- **Opción B:** relación *:* directa, con cuidado y documentando el porqué.

**Comprobación:** ¿Qué es una tabla puente?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 2: Relaciones inactivas (20 min)

**Dimensión de rol con USERELATIONSHIP**

```dax
// Ventas tiene FechaVenta (activa) y FechaEntrega (inactiva)
Ventas por Entrega =
CALCULATE (
    [Total Ventas],
    USERELATIONSHIP ( Calendario[Date], Ventas[FechaEntrega] )
)
```

> Solo una relación entre dos tablas puede estar activa; las demás se activan dentro de CALCULATE.

**Comprobación:** ¿Qué hace USERELATIONSHIP?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 3: Parámetros de campo y grupos de cálculo (25 min)

**Informes flexibles**

- **Parámetros de campo:** Modelado › Nuevo parámetro › Campos: el usuario elige ver por Provincia, Categoría o Canal.
- **Grupos de cálculo:** una sola lógica (YTD, Año anterior, Crecimiento) aplicada a cualquier medida.
- **Dónde se crean:** vista Modelo › Grupo de cálculo (o TMDL en proyectos .pbip).
- **Beneficio:** menos medidas repetidas y un modelo más fácil de mantener.

**Comprobación:** ¿Para qué sirve el Analizador de rendimiento?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 4: Rendimiento (25 min)

**Medir antes de optimizar**

- **Analizador de rendimiento:** Ver › Analizador de rendimiento › Iniciar grabación › Actualizar objetos visuales.
- **Lee los tiempos:** Consulta DAX, Presentación visual y Otros para cada visual.
- **Copia la consulta:** pégala en la vista Consulta DAX para probar versiones.
- **Meta:** cada visual en menos de 1 segundo en un equipo normal.

**Buenas prácticas para un modelo liviano**

| Práctica | Por qué ayuda |
|---|---|
| Quitar columnas que no se usan | Menos memoria y actualización más rápida |
| Reducir la cardinalidad (ej. separar fecha y hora) | La compresión funciona mejor con pocos valores distintos |
| Desactivar Fecha/hora automática | Evita tablas de fecha ocultas por cada columna de fecha |
| Preferir medidas a columnas calculadas | Las medidas no ocupan espacio por fila |
| Esquema estrella | Menos relaciones ambiguas y filtros más rápidos |

> Archivo › Opciones › Datos actuales › Carga de datos › desmarcar Fecha y hora automáticas.

**Comprobación:** ¿Qué es una tabla puente?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

# Taller guiado: Optimizar el informe

**Caso:** El informe de la distribuidora tarda en abrir. Encuentra y corrige los cuellos de botella.

1. Activa el Analizador de rendimiento y registra los tiempos de la página Resumen.
2. Desactiva Fecha/hora automática y quita columnas que no se usan.
3. Reescribe una medida con FILTER sobre toda la tabla usando filtros de columna.
4. Crea un parámetro de campo Dimensión (Provincia, Categoría, Canal).
5. Vuelve a medir y compara.

**Resultado esperado:** Documenta los tiempos antes y después en una tabla.

# Cierre

- **Preguntas rápidas:** las de la sección «Repaso» de [preguntas.md](preguntas.md).
- **Ticket de salida:** ¿Qué optimización aplicarás primero en tu Proyecto Integrador II?
- **Frase de cierre:** «La optimización prematura es la raíz de todos los males.» (Donald Knuth)

# Foro

**Rápido y correcto.** Comparte una captura de tu Analizador de rendimiento antes y después de optimizar. ¿Qué cambio tuvo más efecto?

# Errores comunes

- El modelo pesa 300 MB y tiene una columna con fecha y hora hasta los segundos. ¿Qué propones?
- ¿Por qué solo una relación puede estar activa entre dos tablas?
- ¿Qué ventaja tiene un grupo de cálculo frente a crear 30 medidas YTD?

# Recursos

- Documentación oficial de Power BI: <https://learn.microsoft.com/power-bi/>
- Ruta de aprendizaje PL-300 en Microsoft Learn
- Datos del curso: carpeta `datos/` del repositorio
