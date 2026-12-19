---
title: "Semana 2: Obtener datos: conectores y Power Query"
subtitle: "Power BI: de cero a analista BI · ITLA · Prof. Oliver Díaz Ynoa"
lang: es-DO
---

# Ficha de la sesión

| Elemento | Detalle |
|---|---|
| Nivel | Nivel 1: Básico–Intermedio |
| Semana | 2 de 14 |
| Duración | 3 horas (180 minutos), incluye receso de 10 minutos |
| Herramientas | Power BI Desktop (versión mensual más reciente, instalada desde Microsoft Store) y Power BI Service |
| Datos | Distribuidora Caribeña (datos ficticios de una distribuidora de víveres con 12 sucursales en RD) |
| Ritmo del taller Big Data | Taller · Módulo 2: Importación de datos y Power Query |
| Metodología | Demostración guiada + práctica en parejas + taller con un caso que atraviesa la clase |
| Evaluación de la semana | Práctica semana 2 (5 pts) + foro + investigación |

# Objetivo de la semana

**Objetivo general:** Conectar Power BI a distintos orígenes de datos y decidir el modo de conexión adecuado para cada caso.

**Objetivos específicos (Bloom):**

1. *Comprender:* Explicar qué es Power Query y en qué parte del flujo de trabajo actúa.
2. *Aplicar:* Importar datos desde Excel, CSV, una carpeta de archivos y una página web.
3. *Analizar:* Comparar los modos de conexión Importar, DirectQuery y Direct Lake según volumen, frescura y rendimiento.
4. *Aplicar:* Usar la ventana Navegador y la vista previa para elegir tablas y hojas.
5. *Evaluar:* Justificar qué conector y qué modo usar en un caso de negocio dado.

# Agenda de la clase (3 horas)

| Tiempo | Bloque | Actividad | Técnica |
|---|---|---|---|
| 0:00 – 0:10 | Repaso | Ticket de salida de la semana 1 | Preguntas rápidas |
| 0:10 – 0:35 | 01 · ¿Qué es Power Query? | Motor de extracción y transformación; lenguaje M | Exposición dialogada |
| 0:35 – 1:05 | 02 · Conectores de archivo | Excel, CSV/texto, carpeta, PDF | Demostración |
| 1:05 – 1:25 | 03 · Conectores de base de datos y web | SQL Server, web, SharePoint, OData | Demostración |
| 1:25 – 1:35 | Receso |  |  |
| 1:35 – 2:00 | 04 · Modos de conexión | Importar vs. DirectQuery vs. Direct Lake | Cuadro comparativo |
| 2:00 – 2:45 | Taller guiado | Combinar los CSV mensuales de 2026 con el conector Carpeta | Práctica guiada |
| 2:45 – 3:00 | Cierre | Ticket, práctica, foro e investigación 1 | Reflexión |

# Desarrollo de la clase

## Bloque 1: ¿Qué es Power Query? (25 min)

**Power Query: la cocina de los datos**

- **Qué es:** el motor de Power BI para obtener y transformar datos (también está en Excel y en Fabric).
- **Cómo trabaja:** cada clic queda guardado como un paso aplicado; nada se pierde.
- **Lenguaje:** por debajo escribe en lenguaje M; lo veremos a fondo en la semana 10.
- **Regla de oro:** los datos originales no se modifican: Power Query trabaja sobre una copia.

**Pasos para obtener datos:** Inicio › Obtener datos → Elegir el conector → Navegador: vista previa → Cargar o Transformar datos

> «Transformar datos» abre Power Query; «Cargar» envía los datos directo al modelo.

**Comprobación:** ¿Qué hace el botón Transformar datos de la ventana Navegador?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 2: Conectores de archivo (30 min)

**Conectores de archivo más usados**

| Conector | Cuándo usarlo | Cuidado con |
|---|---|---|
| Libro de Excel | Hojas o tablas de Excel | Preferir tablas con formato (Ctrl+T) sobre rangos sueltos |
| Texto/CSV | Exportaciones de sistemas | Delimitador ( , o ; ), codificación UTF-8 y encabezados |
| Carpeta | Muchos archivos con la misma estructura | Todos deben tener las mismas columnas |
| PDF | Tablas dentro de reportes PDF | Revisar que las columnas no se mezclen |

> Los archivos de práctica están en la carpeta datos/ del repositorio del curso.

**El conector Carpeta**

- **Problema:** cada mes el sistema de facturación genera un CSV nuevo.
- **Solución:** conectar a la carpeta y combinar: los archivos nuevos entran solos al actualizar.
- **Combinar:** Power Query crea una consulta de ejemplo y una función que aplica a cada archivo.
- **Resultado:** una sola tabla con la columna Source.Name para saber de qué mes viene cada fila.

**Comprobación:** ¿Qué condición deben cumplir los archivos para combinarlos con el conector Carpeta?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 3: Bases de datos y web (20 min)

**Más allá de los archivos**

- **SQL Server:** servidor y base de datos; se puede escribir una consulta SQL nativa (lo vieron en Base de Datos II).
- **Web:** tablas de páginas públicas, por ejemplo indicadores de la ONE o del Banco Central.
- **SharePoint/OneDrive:** archivos en la nube que se actualizan sin puerta de enlace.
- **OData y API:** servicios que devuelven JSON; se conectan con Web.Contents (semana 10).

**Comprobación:** Nombra tres modos de conexión y una ventaja de cada uno.

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 4: Modos de conexión (25 min)

**Importar, DirectQuery y Direct Lake**

| Modo | Dónde viven los datos | Ventaja | Limitación |
|---|---|---|---|
| Importar | Copia comprimida dentro del .pbix | Lo más rápido; todo DAX y Power Query disponible | Hay que actualizar para ver datos nuevos |
| DirectQuery | En la base de datos de origen | Datos casi en tiempo real; volúmenes enormes | Más lento; algunas transformaciones no se permiten |
| Direct Lake | Archivos Delta en OneLake (Fabric) | Rapidez de Importar sin copiar datos | Requiere Microsoft Fabric |

> Regla práctica: empieza con Importar; cambia solo si el volumen o la frescura lo exigen.

**Comprobación:** ¿Qué hace el botón Transformar datos de la ventana Navegador?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

# Taller guiado: Combinar los CSV mensuales

**Caso:** La gerencia quiere un solo informe con todas las ventas de 2026, que crezca solo cada mes.

1. Inicio › Obtener datos › Carpeta › selecciona datos/ventas_mensuales.
2. Pulsa Combinar › Combinar y transformar datos; usa el primer archivo como ejemplo.
3. Revisa la consulta generada y la columna Source.Name.
4. Comprueba los tipos de datos de Fecha (Fecha) y Total (Número decimal).
5. Cerrar y aplicar; crea una tabla con Source.Name y la suma de Total.
6. Copia un archivo nuevo en la carpeta y pulsa Actualizar: debe aparecer solo.

**Resultado esperado:** Deben aparecer 11 archivos (enero a noviembre de 2026) y 7,793 filas en total.

# Cierre

- **Preguntas rápidas:** las de la sección «Repaso» de [preguntas.md](preguntas.md).
- **Ticket de salida:** ¿Qué conector usarías para el archivo que más usas en tu trabajo o tus estudios?
- **Frase de cierre:** «Los datos son el nuevo petróleo, pero hay que refinarlos para que valgan.» (Clive Humby)

# Práctica

Ver [practica-semana-02.md](practica-semana-02.md).

# Foro

**Importar o DirectQuery.** La Distribuidora Caribeña quiere ver las ventas del día cada 15 minutos y tiene 5 años de historia (80 millones de filas) en SQL Server. ¿Qué modo de conexión recomiendas? Argumenta con dos ventajas y una limitación.

# Investigación 1 · Datos abiertos dominicanos

Identifica tres portales de datos abiertos de la República Dominicana (por ejemplo datos.gob.do, ONE, BCRD, SIB). Para cada uno: qué datos ofrece, en qué formato, cada cuánto se actualiza y qué conector de Power BI usarías. Entrega un informe de 2 páginas en PDF con fuentes en formato APA.

# Errores comunes

- Un CSV muestra todas las columnas juntas en una sola. ¿Qué configuración revisarías?
- Los montos aparecen como 229,33 y Power BI los toma como texto. ¿Qué pasó?
- ¿Por qué la columna Source.Name es útil después de combinar archivos?

# Recursos

- Documentación oficial de Power BI: <https://learn.microsoft.com/power-bi/>
- Ruta de aprendizaje PL-300 en Microsoft Learn
- Datos del curso: carpeta `datos/` del repositorio
