---
title: "Semana 5: Visualizaciones II: mapas, jerarquías, interacciones y diseño"
subtitle: "Power BI: de cero a analista BI · ITLA · Prof. Oliver Díaz Ynoa"
lang: es-DO
---

# Ficha de la sesión

| Elemento | Detalle |
|---|---|
| Nivel | Nivel 1: Básico–Intermedio |
| Semana | 5 de 14 |
| Duración | 3 horas (180 minutos), incluye receso de 10 minutos |
| Herramientas | Power BI Desktop (versión mensual más reciente, instalada desde Microsoft Store) y Power BI Service |
| Datos | Distribuidora Caribeña (datos ficticios de una distribuidora de víveres con 12 sucursales en RD) |
| Ritmo del taller Big Data | Taller · Módulo 5 (parte 2): dispersión, medidores, mapas, jerarquías e interacciones (M5-E8 a M5-E13) |
| Metodología | Demostración guiada + práctica en parejas + taller con un caso que atraviesa la clase |
| Evaluación de la semana | Práctica semana 5 (5 pts) + foro + investigación |

# Objetivo de la semana

**Objetivo general:** Diseñar un informe interactivo aplicando principios de diseño y storytelling con datos.

**Objetivos específicos (Bloom):**

1. *Aplicar:* Crear gráficos combinados, de dispersión, medidores y mapas con datos de provincias dominicanas.
2. *Aplicar:* Crear jerarquías y usar obtener detalles (drill down) en los objetos visuales.
3. *Aplicar:* Editar las interacciones entre objetos visuales y usar múltiplos pequeños.
4. *Evaluar:* Aplicar principios de diseño: jerarquía visual, patrón Z, alineación y contraste.
5. *Crear:* Diseñar una página de informe con un mensaje principal claro (storytelling).

# Agenda de la clase (3 horas)

| Tiempo | Bloque | Actividad | Técnica |
|---|---|---|---|
| 0:00 – 0:10 | Repaso | Visualizaciones básicas y filtros | Preguntas rápidas |
| 0:10 – 0:35 | 01 · Más objetos visuales | Combinado, dispersión, medidor, cascada | Demostración |
| 0:35 – 1:00 | 02 · Mapas | Mapa de burbujas, mapa coroplético, categoría de datos | Demostración + práctica |
| 1:00 – 1:25 | 03 · Jerarquías e interacciones | Drill down, editar interacciones, múltiplos pequeños | Demostración + práctica |
| 1:25 – 1:35 | Receso |  |  |
| 1:35 – 2:00 | 04 · Diseño y storytelling | Patrón Z, alineación, color, temas | Análisis de casos |
| 2:00 – 2:45 | Taller guiado | Página Geografía y rediseño del resumen | Práctica guiada |
| 2:45 – 3:00 | Cierre | Ticket, práctica, foro e investigación 2 | Reflexión |

# Desarrollo de la clase

## Bloque 1: Más objetos visuales (25 min)

**Objetos visuales para preguntas más ricas**

| Visual | Responde a | Ejemplo |
|---|---|---|
| Líneas y columnas | Dos medidas con escalas distintas | Ventas (columnas) y margen % (línea) |
| Dispersión | Relación entre dos medidas | Cantidad vs. total por cliente |
| Medidor | Avance hacia una meta | Ventas del mes vs. meta |
| Cascada | Qué explica un cambio | Variación de ventas 2025 → 2026 por categoría |
| Embudo | Etapas de un proceso | Pedidos → despachados → cobrados |

> Cada visual debe responder una sola pregunta.

**Comprobación:** ¿Qué gráfico usarías para comparar ventas contra una meta?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 2: Mapas (25 min)

**Mapas con provincias dominicanas**

- **Categoría de datos:** marca Sucursales[Provincia] como «Estado o provincia» y Pais como «País».
- **Ubicación precisa:** usa una columna «Provincia, República Dominicana» para evitar que Santiago caiga en Chile.
- **Mapa de burbujas:** tamaño = ventas; fácil de leer.
- **Mapa coroplético:** color por provincia; requiere que el servicio de mapas reconozca los nombres.

**Comprobación:** ¿Cómo se crea una jerarquía?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 3: Jerarquías e interacciones (25 min)

**Jerarquía y obtener detalles:** Región → Provincia → Sucursal → Vendedor

> Clic derecho en el campo › Crear jerarquía. En el visual, usa las flechas para bajar y subir de nivel.

**Interacciones entre objetos visuales**

- **Por defecto:** un clic en un visual filtra o resalta a los demás.
- **Editar interacciones:** Formato › Editar interacciones: elige filtrar, resaltar o ninguno.
- **Múltiplos pequeños:** repite el mismo gráfico por cada valor de un campo (ej. un gráfico por región).
- **Información sobre herramientas:** agrega campos al tooltip para dar contexto sin saturar.

**Comprobación:** ¿Qué hace Editar interacciones?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 4: Diseño y storytelling (25 min)

**Principios de diseño de informes**

- **Patrón Z:** lo más importante arriba a la izquierda; el detalle abajo a la derecha.
- **Jerarquía:** tarjetas grandes arriba, gráficos en el medio, tablas al final.
- **Alineación:** Formato › Alinear y Distribuir; usa la cuadrícula y márgenes iguales.
- **Menos es más:** quita bordes, sombras, 3D y colores que no aportan.

**Contar una historia con datos**

- **Contexto:** ¿quién lo lee y qué decisión debe tomar?
- **Mensaje:** una frase que resume la página.
- **Evidencia:** los visuales que sostienen el mensaje, nada más.
- **Acción:** qué se recomienda hacer (Cole Nussbaumer Knaflic, Storytelling con datos).

**Comprobación:** ¿Qué gráfico usarías para comparar ventas contra una meta?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

# Taller guiado: Página Geografía

**Caso:** La gerencia quiere saber dónde vender más y si las sucursales nuevas van bien.

1. Crea la jerarquía Región › Provincia › Sucursal en la tabla Sucursales.
2. Mapa de burbujas: Provincia (con categoría de datos) y Total en tamaño.
3. Barras: Total por la jerarquía; prueba obtener detalles.
4. Dispersión: por Cliente, eje X Cantidad, eje Y Total, leyenda TipoNegocio.
5. Edita las interacciones para que el mapa filtre las barras pero no la dispersión.
6. Alinea y distribuye; escribe un título-mensaje para la página.

**Resultado esperado:** Santo Domingo y el Distrito Nacional deben aparecer como las provincias con más ventas.

# Cierre

- **Preguntas rápidas:** las de la sección «Repaso» de [preguntas.md](preguntas.md).
- **Ticket de salida:** En una frase, ¿qué mensaje cuenta tu página Geografía?
- **Frase de cierre:** «Lo que se mide, se gestiona.» (Peter Drucker)

# Práctica

Ver [practica-semana-05.md](practica-semana-05.md).

# Foro

**Una página, un mensaje.** Publica una captura de tu página Geografía y escribe en una frase el mensaje principal. ¿Se entiende en 5 segundos?

# Investigación 2 · Principios de visualización

Lee el capítulo 1 de «Storytelling con datos» (Cole Nussbaumer Knaflic) y la guía oficial de Microsoft «Sugerencias para diseñar informes atractivos». Resume 6 principios y muestra cómo aplicaste cada uno en tu informe (captura + explicación). Entrega en PDF, 3 páginas, APA.

# Errores comunes

- Santiago aparece en Chile en el mapa. ¿Cómo lo corriges?
- Un gráfico de dispersión muestra un punto muy lejos del resto. ¿Qué podría significar para el negocio?
- ¿Por qué el patrón Z ubica las tarjetas arriba a la izquierda?

# Recursos

- Documentación oficial de Power BI: <https://learn.microsoft.com/power-bi/>
- Ruta de aprendizaje PL-300 en Microsoft Learn
- Datos del curso: carpeta `datos/` del repositorio
