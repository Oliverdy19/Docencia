---
title: "Semana 3: Limpieza y transformación de datos con Power Query"
subtitle: "Power BI: de cero a analista BI · ITLA · Prof. Oliver Díaz Ynoa"
lang: es-DO
---

# Ficha de la sesión

| Elemento | Detalle |
|---|---|
| Nivel | Nivel 1: Básico–Intermedio |
| Semana | 3 de 14 |
| Duración | 3 horas (180 minutos), incluye receso de 10 minutos |
| Herramientas | Power BI Desktop (versión mensual más reciente, instalada desde Microsoft Store) y Power BI Service |
| Datos | Distribuidora Caribeña (datos ficticios de una distribuidora de víveres con 12 sucursales en RD) |
| Ritmo del taller Big Data | Taller · Módulo 4: Limpiando y transformando datos (Ejercicio M3-E1) |
| Metodología | Demostración guiada + práctica en parejas + taller con un caso que atraviesa la clase |
| Evaluación de la semana | Práctica semana 3 (5 pts) + foro |

# Objetivo de la semana

**Objetivo general:** Limpiar y transformar un conjunto de datos con errores para dejarlo listo para el análisis.

**Objetivos específicos (Bloom):**

1. *Aplicar:* Quitar filas superiores, duplicados, vacíos y errores en Power Query.
2. *Aplicar:* Asignar tipos de datos correctos usando la configuración regional adecuada.
3. *Aplicar:* Estandarizar texto (recortar, limpiar, mayúsculas) y reemplazar valores.
4. *Crear:* Agregar columnas personalizadas, condicionales y a partir de ejemplos.
5. *Evaluar:* Revisar la calidad de los datos con Calidad, Distribución y Perfil de columna.

# Agenda de la clase (3 horas)

| Tiempo | Bloque | Actividad | Técnica |
|---|---|---|---|
| 0:00 – 0:10 | Repaso | Conectores y modos de conexión | Preguntas rápidas |
| 0:10 – 0:30 | 01 · Perfilar los datos | Calidad, distribución y perfil de columna | Demostración |
| 0:30 – 1:00 | 02 · Filas y columnas | Quitar/conservar filas, elegir, mover y dividir columnas | Demostración + práctica |
| 1:00 – 1:25 | 03 · Tipos de datos y texto | Tipos, configuración regional, recortar, reemplazar | Demostración + práctica |
| 1:25 – 1:35 | Receso |  |  |
| 1:35 – 2:00 | 04 · Columnas nuevas | Personalizada, condicional, a partir de ejemplos, fecha | Demostración |
| 2:00 – 2:45 | Taller guiado | Limpiar ventas_sucias.csv | Práctica guiada |
| 2:45 – 3:00 | Cierre | Ticket, práctica, foro y asignación del Proyecto Integrador I | Reflexión |

# Desarrollo de la clase

## Bloque 1: Perfilar antes de limpiar (20 min)

**Mira tus datos antes de tocarlos**

- **Calidad de columna:** porcentaje de valores válidos, con error y vacíos.
- **Distribución:** valores distintos y únicos de cada columna.
- **Perfil de columna:** estadísticas y gráfico de frecuencias de la columna elegida.
- **Importante:** por defecto se perfilan solo 1,000 filas: cámbialo a «todo el conjunto de datos» en la barra de estado.

**Comprobación:** ¿Por qué es mejor «Quitar otras columnas» que «Quitar columnas»?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 2: Filas y columnas (30 min)

**Quitar o conservar filas**

| Quitar filas | Conservar filas |
|---|---|
| Filas superiores (encabezados del sistema) | Filas superiores o inferiores |
| Duplicados | Intervalo de filas |
| Filas en blanco | Duplicados (para auditarlos) |
| Errores | Errores (para revisarlos) |

**Trabajar con columnas**

- **Elegir columnas:** deja solo lo que el informe necesita: menos columnas, modelo más liviano.
- **Quitar otras columnas:** más seguro que quitar: si el origen agrega columnas, no entran.
- **Dividir columna:** por delimitador o por número de caracteres (ej. código de área de un teléfono).
- **Usar primera fila como encabezado:** cuando los títulos llegaron como datos.

**Comprobación:** ¿Qué muestra la opción Calidad de columna?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 3: Tipos de datos y texto (25 min)

**Tipos de datos en Power Query**

| Tipo | Ejemplo | Para qué |
|---|---|---|
| Número decimal | 229.33 | Montos y precios |
| Número entero | 12 | Cantidades y códigos numéricos |
| Fecha | 15/03/2025 | Ejes de tiempo y tabla calendario |
| Texto | Santo Domingo | Categorías y nombres |
| Verdadero/Falso | TRUE | Indicadores (¿exento de ITBIS?) |

> Fechas en formato día/mes: usa Cambiar tipo › Usar configuración regional › Español (República Dominicana).

**Estandarizar texto**

- **Recortar:** quita espacios al inicio y al final: « santo domingo» → «santo domingo».
- **Poner en mayúscula cada palabra:** «SANTO DOMINGO» → «Santo Domingo».
- **Reemplazar valores:** «Sto. Dgo.» → «Santo Domingo»; «SPM» → «San Pedro de Macorís».
- **Extraer:** quitar «RD$» y las comas de un precio antes de convertirlo a número.

**Comprobación:** ¿Para qué sirve la configuración regional al cambiar el tipo de una fecha?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 4: Columnas nuevas (25 min)

**Columna personalizada (lenguaje M)**

```powerquery
// Agregar columna › Columna personalizada
= [Cantidad] * [PrecioUnitario]

// Columna condicional escrita en M
= if [Total] >= 10000 then "Grande"
  else if [Total] >= 2000 then "Mediana"
  else "Pequeña"
```

> La columna condicional también se crea con el asistente, sin escribir código.

**Columnas de fecha y a partir de ejemplos**

- **Fecha:** Agregar columna › Fecha › Año, Mes, Nombre del mes, Día de la semana.
- **A partir de ejemplos:** escribes dos o tres resultados y Power Query deduce la fórmula.
- **Índice:** numera las filas; útil para auditar el orden original.
- **Buenas prácticas:** renombra cada paso con un nombre claro: «Quitar encabezado del sistema».

**Comprobación:** ¿Por qué es mejor «Quitar otras columnas» que «Quitar columnas»?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

# Taller guiado: Limpiar ventas_sucias.csv

**Caso:** El sistema de facturación exportó las ventas de 2025 con errores. Déjalas listas para analizar.

1. Obtener datos › Texto/CSV › ventas_sucias.csv › Transformar datos (delimitador punto y coma).
2. Quita las 2 filas superiores y usa la primera fila como encabezado.
3. Fecha: tipo Fecha con configuración regional; las que den error se revisan con Conservar errores.
4. Provincia: Recortar y Poner en mayúscula cada palabra; luego Reemplazar valores: D.N. → Distrito Nacional, Sto. Dgo. → Santo Domingo, Stgo → Santiago, Spm / San Pedro De Macoris / San Pedro De Macorís → San Pedro de Macorís.
5. PrecioUnitario: reemplazar «RD$» y «,» por nada y cambiar a Número decimal.
6. Canal: Poner en mayúscula cada palabra y reemplazar Whatsapp → WhatsApp; Categoria vacía → «Sin categoría».
7. Quitar duplicados por Factura; quitar filas con Cantidad vacía.
8. Agregar columna condicional TamañoVenta (Grande ≥ 10,000; Mediana ≥ 2,000; Pequeña).

**Resultado esperado:** Deben quedar 12 provincias distintas, 4 canales y 8,902 facturas sin duplicados (antes de quitar cantidades vacías).

# Cierre

- **Preguntas rápidas:** las de la sección «Repaso» de [preguntas.md](preguntas.md).
- **Ticket de salida:** ¿Cuál fue el error de los datos que más te sorprendió y cómo lo resolviste?
- **Frase de cierre:** «Basura entra, basura sale.» (Principio GIGO de la informática)

# Práctica

Ver [practica-semana-03.md](practica-semana-03.md).

# Foro

**El costo de los datos sucios.** Busca o imagina un caso en el que un dato mal escrito provocó una mala decisión (un precio, una provincia, una fecha). Explica qué paso de Power Query lo habría evitado.

# Errores comunes

- Después de Recortar, la provincia sigue apareciendo dos veces. ¿Qué otra causa puede haber?
- Un precio «RD$1,250.00» da error al convertirlo a número. Explica por qué y cómo arreglarlo.
- ¿Qué riesgo tiene quitar duplicados usando todas las columnas en lugar de la columna Factura?

# Recursos

- Documentación oficial de Power BI: <https://learn.microsoft.com/power-bi/>
- Ruta de aprendizaje PL-300 en Microsoft Learn
- Datos del curso: carpeta `datos/` del repositorio
