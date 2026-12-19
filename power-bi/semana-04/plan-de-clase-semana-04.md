---
title: "Semana 4: Visualizaciones I: gráficos, tablas, segmentaciones y filtros"
subtitle: "Power BI: de cero a analista BI · ITLA · Prof. Oliver Díaz Ynoa"
lang: es-DO
---

# Ficha de la sesión

| Elemento | Detalle |
|---|---|
| Nivel | Nivel 1: Básico–Intermedio |
| Semana | 4 de 14 |
| Duración | 3 horas (180 minutos), incluye receso de 10 minutos |
| Herramientas | Power BI Desktop (versión mensual más reciente, instalada desde Microsoft Store) y Power BI Service |
| Datos | Distribuidora Caribeña (datos ficticios de una distribuidora de víveres con 12 sucursales en RD) |
| Ritmo del taller Big Data | Taller · Módulo 5 (parte 1): visualizaciones simples, tablas, segmentaciones y filtros (M5-E1 a M5-E7) |
| Metodología | Demostración guiada + práctica en parejas + taller con un caso que atraviesa la clase |
| Evaluación de la semana | Práctica semana 4 (5 pts) + foro |

# Objetivo de la semana

**Objetivo general:** Construir y personalizar los objetos visuales básicos de un informe y controlar qué datos muestran mediante segmentaciones y filtros.

**Objetivos específicos (Bloom):**

1. *Comprender:* Elegir el gráfico adecuado según la pregunta: comparación, tendencia, composición o detalle.
2. *Aplicar:* Crear gráficos de barras, columnas, líneas, áreas y anillos y aplicar formato.
3. *Aplicar:* Usar tablas, matrices, tarjetas y KPI con formato de moneda RD$.
4. *Aplicar:* Configurar segmentaciones y filtros de objeto visual, de página y de informe.
5. *Analizar:* Cambiar el resumen de un campo (suma, promedio, recuento) e interpretar el resultado.

# Agenda de la clase (3 horas)

| Tiempo | Bloque | Actividad | Técnica |
|---|---|---|---|
| 0:00 – 0:10 | Repaso | Pasos de limpieza | Preguntas rápidas |
| 0:10 – 0:35 | 01 · Elegir el gráfico correcto | Comparación, tendencia, composición, detalle | Análisis de casos |
| 0:35 – 1:05 | 02 · Gráficos básicos y formato | Barras, columnas, líneas, áreas, anillos; colores y etiquetas | Demostración + práctica |
| 1:05 – 1:30 | 03 · Tablas, matrices y tarjetas | Formato de moneda, totales y KPI | Demostración + práctica |
| 1:30 – 1:40 | Receso |  |  |
| 1:40 – 2:05 | 04 · Segmentaciones y filtros | Niveles de filtro y opciones de resumen | Demostración |
| 2:05 – 2:45 | Taller guiado | Página Resumen comercial | Práctica guiada |
| 2:45 – 3:00 | Cierre | Ticket, práctica y foro | Reflexión |

# Desarrollo de la clase

## Bloque 1: Elegir el gráfico correcto (25 min)

**¿Qué quiero mostrar?**

| Pregunta | Gráfico recomendado | Ejemplo en la distribuidora |
|---|---|---|
| Comparar categorías | Barras o columnas | Ventas por provincia |
| Ver una tendencia | Líneas o áreas | Ventas mensuales 2024–2026 |
| Mostrar composición | Anillo (pocas partes) o barras apiladas | Ventas por canal |
| Dar un número clave | Tarjeta o KPI | Total facturado del mes |
| Ver el detalle | Tabla o matriz | Ventas por vendedor y mes |

> Si hay más de 5 categorías, evita el gráfico circular: usa barras ordenadas.

**Comprobación:** ¿Qué gráfico usarías para mostrar la tendencia mensual de ventas?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 2: Gráficos básicos y formato (30 min)

**Formato que comunica**

- **Ordena:** de mayor a menor: el ojo compara mejor.
- **Etiqueta:** activa etiquetas de datos y quita la cuadrícula si sobran.
- **Un color con intención:** un color base y un color de énfasis para lo que importa.
- **Títulos que responden:** «Santo Domingo concentra el 29 % de las ventas» en lugar de «Ventas por provincia».

**Barras apiladas vs. agrupadas**

| Apiladas | Agrupadas |
|---|---|
| Muestran el total y su composición | Comparan segmentos lado a lado |
| Difícil comparar los segmentos del medio | No muestran el total directamente |
| 100 % apiladas: solo proporciones | Pocas series (2 a 4) |

**Comprobación:** ¿Qué diferencia hay entre un filtro de página y uno de informe?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 3: Tablas, matrices y tarjetas (25 min)

**Detalle y números clave**

- **Tabla:** lista plana: cada fila un registro o un grupo.
- **Matriz:** filas y columnas con subtotales; se puede expandir (+/–).
- **Tarjeta y tarjeta múltiple:** un número grande; formato RD$ con abreviatura (M, K).
- **KPI:** valor actual frente a una meta, con color de semáforo.

**Comprobación:** ¿Cuándo se usa Recuento distinto?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 4: Segmentaciones y filtros (25 min)

**Niveles de filtro**

| Nivel | Afecta a | Lo ve el usuario |
|---|---|---|
| Segmentación (slicer) | Toda la página (o las páginas sincronizadas) | Sí, en el lienzo |
| Filtro de objeto visual | Solo ese objeto visual | En el panel Filtros |
| Filtro de página | Todos los objetos de la página | En el panel Filtros |
| Filtro de informe | Todas las páginas | En el panel Filtros |

> Usa Ver › Sincronizar segmentaciones para que una segmentación de Año funcione en varias páginas.

**Opciones de resumen**

- **Suma:** por defecto en campos numéricos.
- **Promedio, mínimo, máximo:** útil para precios y tiempos.
- **Recuento (distinto):** ¿cuántos clientes compraron? Recuento distinto de ClienteID.
- **No resumir:** para códigos numéricos como un año o un ID.

**Comprobación:** ¿Qué gráfico usarías para mostrar la tendencia mensual de ventas?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

# Taller guiado: Página Resumen comercial

**Caso:** Construye la primera página del tablero que usará la gerencia cada lunes.

1. Carga DistribuidoraCaribena.xlsx completo (6 hojas).
2. Tarjetas: Total vendido, Cantidad de facturas (recuento de Factura) y Clientes (recuento distinto).
3. Barras horizontales: Total por Provincia, ordenadas de mayor a menor.
4. Líneas: Total por Fecha (Año › Mes).
5. Anillo: Total por Canal.
6. Matriz: Categoría en filas, Año en columnas, Total en valores con formato RD$.
7. Segmentaciones: Año (botones) y Región (lista desplegable).
8. Filtro de informe: excluir devoluciones (Cantidad > 0).

**Resultado esperado:** Con el filtro de devoluciones, el número de facturas baja en 259 (las devoluciones de la base).

# Cierre

- **Preguntas rápidas:** las de la sección «Repaso» de [preguntas.md](preguntas.md).
- **Ticket de salida:** ¿Qué título le pondrías a tu gráfico de provincias para que cuente una historia?
- **Frase de cierre:** «El mayor valor de una imagen es cuando nos obliga a ver lo que nunca esperábamos ver.» (John W. Tukey)

# Práctica

Ver [practica-semana-04.md](practica-semana-04.md).

# Foro

**El gráfico engañoso.** Comparte un gráfico publicado por un medio o una institución (dominicana o internacional) que pueda engañar al lector (ejes cortados, áreas 3D, colores). Explica el problema y cómo lo rediseñarías en Power BI.

# Errores comunes

- Un gráfico circular tiene 12 provincias. ¿Qué problema tiene y qué propones?
- Una tarjeta suma el campo Año y muestra 50,650. ¿Qué pasó?
- La segmentación de Año no afecta la página 2. ¿Qué falta configurar?

# Recursos

- Documentación oficial de Power BI: <https://learn.microsoft.com/power-bi/>
- Ruta de aprendizaje PL-300 en Microsoft Learn
- Datos del curso: carpeta `datos/` del repositorio
