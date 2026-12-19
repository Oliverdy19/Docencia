---
title: "Semana 9: Inteligencia de tiempo"
subtitle: "Power BI: de cero a analista BI · ITLA · Prof. Oliver Díaz Ynoa"
lang: es-DO
---

# Ficha de la sesión

| Elemento | Detalle |
|---|---|
| Nivel | Nivel 2: Avanzado |
| Semana | 9 de 14 |
| Duración | 3 horas (180 minutos), incluye receso de 10 minutos |
| Herramientas | Power BI Desktop (versión mensual más reciente, instalada desde Microsoft Store) y Power BI Service |
| Datos | Distribuidora Caribeña (datos ficticios de una distribuidora de víveres con 12 sucursales en RD) |
| Ritmo del taller Big Data | No aplica (contenido propio del curso) |
| Metodología | Demostración guiada + práctica en parejas + taller con un caso que atraviesa la clase |
| Evaluación de la semana | Práctica semana 9 (5 pts) + foro + investigación |

# Objetivo de la semana

**Objetivo general:** Analizar el desempeño en el tiempo con funciones de inteligencia de tiempo sobre una tabla calendario correcta.

**Objetivos específicos (Bloom):**

1. *Comprender:* Explicar los requisitos de una tabla de fechas (continua, sin huecos, marcada).
2. *Aplicar:* Calcular acumulados (TOTALYTD, DATESYTD, DATESMTD) y períodos anteriores (SAMEPERIODLASTYEAR, DATEADD).
3. *Aplicar:* Calcular crecimiento interanual y promedios móviles con DATESINPERIOD.
4. *Analizar:* Interpretar la estacionalidad de las ventas (diciembre, Semana Santa).
5. *Crear:* Construir una página de tendencias con comparaciones de período.

# Agenda de la clase (3 horas)

| Tiempo | Bloque | Actividad | Técnica |
|---|---|---|---|
| 0:00 – 0:10 | Repaso | Contextos e iteradores | Preguntas rápidas |
| 0:10 – 0:30 | 01 · La tabla de fechas | Requisitos, CALENDARAUTO, año fiscal | Exposición |
| 0:30 – 1:05 | 02 · Acumulados | YTD, QTD, MTD | Demostración + práctica |
| 1:05 – 1:35 | 03 · Comparar períodos | SAMEPERIODLASTYEAR, DATEADD, PARALLELPERIOD | Demostración + práctica |
| 1:35 – 1:45 | Receso |  |  |
| 1:45 – 2:05 | 04 · Promedios móviles | DATESINPERIOD y estacionalidad | Demostración |
| 2:05 – 2:45 | Taller guiado | Página Tendencias y asignación del Proyecto II | Práctica guiada |
| 2:45 – 3:00 | Cierre | Ticket, práctica, foro e investigación 3 | Reflexión |

# Desarrollo de la clase

## Bloque 1: La tabla de fechas (20 min)

**Requisitos para que funcione la inteligencia de tiempo**

- **Continua:** todas las fechas desde el 1 de enero del primer año hasta el 31 de diciembre del último.
- **Sin duplicados:** una fila por día.
- **Marcada:** Herramientas de tabla › Marcar como tabla de fechas.
- **Relacionada:** Calendario[Date] (1) → Ventas[Fecha] (*).

**Comprobación:** ¿Qué requisitos debe cumplir una tabla de fechas?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 2: Acumulados (35 min)

**Acumulado del año, trimestre y mes**

```dax
Ventas YTD = TOTALYTD ( [Total Ventas], Calendario[Date] )

Ventas QTD = TOTALQTD ( [Total Ventas], Calendario[Date] )

Ventas MTD =
CALCULATE ( [Total Ventas], DATESMTD ( Calendario[Date] ) )
```

> Año fiscal distinto (ej. julio–junio): TOTALYTD([Total Ventas], Calendario[Date], "30/6").

**Comprobación:** ¿Qué devuelve SAMEPERIODLASTYEAR?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 3: Comparar períodos (30 min)

**Año anterior y crecimiento**

```dax
Ventas Año Anterior =
CALCULATE ( [Total Ventas], SAMEPERIODLASTYEAR ( Calendario[Date] ) )

Ventas Mes Anterior =
CALCULATE ( [Total Ventas], DATEADD ( Calendario[Date], -1, MONTH ) )

Crecimiento % =
DIVIDE ( [Total Ventas] - [Ventas Año Anterior], [Ventas Año Anterior] )
```

> 2026 llega solo hasta noviembre: compara meses equivalentes para no subestimar el crecimiento.

**Comprobación:** ¿Para qué sirve un promedio móvil?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 4: Promedios móviles y estacionalidad (20 min)

**Promedio móvil de 3 meses**

```dax
Promedio Móvil 3M =
VAR Periodo =
    DATESINPERIOD ( Calendario[Date], MAX ( Calendario[Date] ), -3, MONTH )
RETURN
    DIVIDE ( CALCULATE ( [Total Ventas], Periodo ), 3 )
```

> El promedio móvil suaviza picos (diciembre) y deja ver la tendencia real.

**Leer la estacionalidad**

- **Diciembre:** el mes más fuerte: Navidad y doble sueldo.
- **Semana Santa:** pico en víveres y bebidas en marzo/abril.
- **Domingos:** ventas bajas: la ruta no despacha.
- **Comparar bien:** mes contra el mismo mes del año anterior, no contra el mes previo.

**Comprobación:** ¿Qué requisitos debe cumplir una tabla de fechas?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

# Taller guiado: Página Tendencias

**Caso:** La gerencia quiere saber si 2026 va mejor que 2025.

1. Crea Ventas YTD, Ventas Año Anterior y Crecimiento %.
2. Gráfico de líneas: Mes en eje X, Total Ventas y Ventas Año Anterior.
3. Matriz: Año › Mes con Total, YTD y Crecimiento % (formato condicional verde/rojo).
4. Agrega Promedio Móvil 3M al gráfico de líneas.
5. Tarjeta KPI: Ventas YTD 2026 vs. Ventas YTD 2025 a la misma fecha.

**Resultado esperado:** Enero–noviembre 2026 debe compararse con enero–noviembre 2025, no con el año completo.

# Cierre

- **Preguntas rápidas:** las de la sección «Repaso» de [preguntas.md](preguntas.md).
- **Ticket de salida:** Escribe un hallazgo de estacionalidad que hayas descubierto hoy.
- **Frase de cierre:** «El tiempo es el recurso más escaso; si no se gestiona, nada más puede gestionarse.» (Peter Drucker)

# Práctica

Ver [practica-semana-09.md](practica-semana-09.md).

# Foro

**¿Vamos mejor que el año pasado?.** Con tu página Tendencias, responde: ¿2026 va mejor que 2025? Justifica con dos números y explica por qué comparar contra el año completo sería un error.

# Investigación 3 · Calendarios personalizados e inteligencia de tiempo

Investiga en la documentación oficial de Microsoft las novedades recientes de inteligencia de tiempo en Power BI (calendarios personalizados, semanas ISO, años fiscales). Explica cuándo conviene usarlas frente a las funciones clásicas. Entrega 2 páginas, APA, con al menos 3 fuentes oficiales.

# Errores comunes

- Ventas YTD muestra el mismo valor que Total Ventas. ¿Qué puede estar mal?
- ¿Por qué comparar noviembre 2026 con octubre 2026 puede engañar?
- Crecimiento % da vacío en 2024. ¿Es un error?

# Recursos

- Documentación oficial de Power BI: <https://learn.microsoft.com/power-bi/>
- Ruta de aprendizaje PL-300 en Microsoft Learn
- Datos del curso: carpeta `datos/` del repositorio
