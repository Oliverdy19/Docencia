---
title: "Semana 1: Introducción a la inteligencia de negocios y a Power BI"
subtitle: "Power BI: de cero a analista BI · ITLA · Prof. Oliver Díaz Ynoa"
lang: es-DO
---

# Ficha de la sesión

| Elemento | Detalle |
|---|---|
| Nivel | Nivel 1: Básico–Intermedio |
| Semana | 1 de 14 |
| Duración | 3 horas (180 minutos), incluye receso de 10 minutos |
| Herramientas | Power BI Desktop (versión mensual más reciente, instalada desde Microsoft Store) y Power BI Service |
| Datos | Distribuidora Caribeña (datos ficticios de una distribuidora de víveres con 12 sucursales en RD) |
| Ritmo del taller Big Data | Taller · Módulo 1: ¿Qué es Power BI?, componentes, interfaz y área de trabajo |
| Metodología | Demostración guiada + práctica en parejas + taller con un caso que atraviesa la clase |
| Evaluación de la semana | Práctica semana 1 (5 pts) + foro |

# Objetivo de la semana

**Objetivo general:** Explicar qué es la inteligencia de negocios y construir un primer informe en Power BI Desktop a partir de un archivo de Excel.

**Objetivos específicos (Bloom):**

1. *Recordar:* Nombrar los componentes de Power BI (Desktop, Service, Mobile, Report Builder, Report Server) y para qué sirve cada uno.
2. *Comprender:* Describir el flujo de trabajo habitual: obtener datos → transformar → modelar → visualizar → publicar.
3. *Aplicar:* Instalar Power BI Desktop y comprobar que cumple los requisitos del equipo.
4. *Aplicar:* Identificar las cuatro vistas (Informe, Tabla, Modelo y Consulta DAX) y los paneles Datos, Visualizaciones y Filtros.
5. *Crear:* Construir un informe de una página con tres objetos visuales a partir de DistribuidoraCaribena.xlsx.

# Agenda de la clase (3 horas)

| Tiempo | Bloque | Actividad | Técnica |
|---|---|---|---|
| 0:00 – 0:15 | Bienvenida y encuadre | Presentación del curso, reglas, evaluación y aula virtual | Exposición dialogada |
| 0:15 – 0:35 | 01 · ¿Qué es BI? | Del dato a la decisión: ejemplos en una distribuidora dominicana | Lluvia de ideas |
| 0:35 – 1:00 | 02 · El ecosistema Power BI | Componentes, licencias y flujo de trabajo | Mapa conceptual |
| 1:00 – 1:20 | 03 · Instalación | Microsoft Store vs. instalador, requisitos y primer arranque | Demostración + verificación en parejas |
| 1:20 – 1:30 | Receso |  |  |
| 1:30 – 2:00 | 04 · Recorrido por la interfaz | Cinta, vistas, paneles y lienzo | Demostración guiada |
| 2:00 – 2:45 | Taller guiado | Primer informe: ventas por categoría, por mes y total | Práctica guiada |
| 2:45 – 3:00 | Cierre | Ticket de salida, práctica y foro | Reflexión |

# Desarrollo de la clase

## Bloque 1: ¿Qué es la inteligencia de negocios? (20 min)

**Del dato a la decisión**

- **Dato:** un registro suelto: «Colmado Don Pancho compró 12 fardos de arroz el 3 de marzo».
- **Información:** datos organizados: «las ventas de víveres subieron 8 % en marzo».
- **Conocimiento:** patrones: «cada diciembre se duplican las ventas de bebidas en La Altagracia».
- **Decisión:** acción: «aumentar el inventario de bebidas en Higüey desde noviembre».

**¿Qué hace un analista BI?**

- **Pregunta:** parte de una pregunta del negocio, no de un gráfico bonito.
- **Prepara:** consigue los datos, los limpia y los relaciona.
- **Comunica:** construye informes que se entienden en 5 segundos.
- **Acompaña:** ayuda a que la decisión se tome y mide su resultado.

**Comprobación:** ¿Qué diferencia hay entre Power BI Desktop y Power BI Service?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 2: El ecosistema Power BI (25 min)

**Componentes de Power BI**

| Componente | Qué es | Para qué lo usamos |
|---|---|---|
| Power BI Desktop | Aplicación gratuita para Windows | Conectar, transformar, modelar y diseñar informes |
| Power BI Service | Servicio en la nube (app.powerbi.com) | Publicar, compartir, actualizar y crear paneles |
| Power BI Mobile | App para Android e iOS | Consultar informes y recibir alertas |
| Report Builder | Diseñador de informes paginados | Facturas, listados y reportes para imprimir |
| Report Server | Servidor local (on-premises) | Publicar sin usar la nube |

> Power BI forma parte de Microsoft Fabric, la plataforma de datos de Microsoft.

**El flujo de trabajo habitual:** Obtener datos → Transformar (Power Query) → Modelar (relaciones y DAX) → Visualizar (informe) → Publicar y compartir (Service)

> Este flujo es el mapa del curso: cada semana profundiza en uno de estos pasos.

**Comprobación:** Ordena el flujo de trabajo: visualizar, obtener datos, publicar, modelar, transformar.

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 3: Instalación de Power BI Desktop (20 min)

**Dos formas de instalarlo**

| Microsoft Store (recomendada) | Instalador (.exe 64 bits) |
|---|---|
| Se actualiza sola cada mes | Centro de descargas de Microsoft |
| No pide permisos de administrador | Requiere permisos de administrador |
| Detecta el idioma del equipo | Las actualizaciones son manuales |

**Requisitos mínimos**

- **Sistema:** Windows 10 o superior (no existe versión para Mac: usar máquina virtual o un laboratorio del ITLA).
- **Memoria:** 2 GB disponibles como mínimo; se recomiendan 4 GB o más.
- **Pantalla:** 1440×900 o superior y escala de Windows al 100 %.
- **Componentes:** .NET 4.7.2 o superior, Microsoft Edge y WebView2.

**Comprobación:** ¿Por qué se recomienda instalar Power BI Desktop desde la Microsoft Store?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 4: Recorrido por la interfaz (30 min)

**Las cuatro vistas**

- **Informe:** el lienzo donde se diseñan las páginas del informe.
- **Tabla:** muestra los datos cargados en el modelo, fila por fila.
- **Modelo:** muestra las tablas y sus relaciones.
- **Consulta DAX:** permite escribir y ejecutar consultas DAX sobre el modelo.

**Paneles del área de trabajo**

- **Datos:** tablas y campos del modelo; se arrastran al lienzo.
- **Visualizaciones:** tipos de objeto visual y sus pozos (Eje X, Eje Y, Leyenda…).
- **Filtros:** filtros del objeto visual, de la página y de todas las páginas.
- **Formato:** pincel para personalizar colores, títulos, etiquetas y fondo.

**Comprobación:** ¿Qué diferencia hay entre Power BI Desktop y Power BI Service?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

# Taller guiado: Mi primer informe

**Caso:** Con DistribuidoraCaribena.xlsx (hojas Ventas y Productos) construye un informe de una página.

1. Inicio › Obtener datos › Libro de Excel › selecciona las hojas Ventas y Productos › Cargar.
2. Vista Modelo: confirma la relación Productos[ProductoID] → Ventas[ProductoID].
3. Inserta una tarjeta con la suma de Ventas[Total].
4. Inserta un gráfico de columnas: Productos[Categoria] en el eje X y Ventas[Total] en el eje Y.
5. Inserta un gráfico de líneas: Ventas[Fecha] (jerarquía Año › Mes) y Ventas[Total].
6. Ponle título a la página y guarda como S01_Apellido.pbix.

**Resultado esperado:** La tarjeta debe mostrar RD$102.25 M (total facturado de enero 2024 a noviembre 2026). Víveres es la categoría con más ventas.

# Cierre

- **Preguntas rápidas:** las de la sección «Repaso» de [preguntas.md](preguntas.md).
- **Ticket de salida:** Escribe en una línea: ¿qué pregunta de negocio te gustaría responder con Power BI al final del curso?
- **Frase de cierre:** «Sin datos, solo eres otra persona con una opinión.» (W. Edwards Deming)

# Práctica

Ver [practica-semana-01.md](practica-semana-01.md).

# Foro

**¿Dónde has visto un tablero?.** Describe una decisión real (de tu trabajo, de un negocio de tu familia o de una institución dominicana) que se tomaría mejor con un tablero de datos. Indica: la pregunta del negocio, qué datos harían falta y quién usaría el tablero.

# Errores comunes

- Un compañero tiene una Mac. ¿Qué alternativas tiene para seguir el curso?
- Un informe muestra 40 gráficos en una página. ¿Qué problema de comunicación tiene?
- ¿En qué vista revisarías si dos tablas están relacionadas?

# Recursos

- Documentación oficial de Power BI: <https://learn.microsoft.com/power-bi/>
- Ruta de aprendizaje PL-300 en Microsoft Learn
- Datos del curso: carpeta `datos/` del repositorio
