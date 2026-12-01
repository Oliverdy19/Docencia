---
title: "Semana 10: Integración de Python y SQL"
subtitle: "Programación II para Analistas de Datos · ITLA · Prof. Oliver Díaz Ynoa"
lang: es-DO
---

# Ficha de la sesión

| Elemento | Detalle |
|---|---|
| Módulo | III: Manejo, limpieza y automatización de datasets |
| Semana | 10 de 13 |
| Enfoque | Integración de herramientas |
| Duración | 3 horas (180 minutos), incluye receso de 10 minutos |
| Prerrequisitos | Consultas SQL con JOIN y GROUP BY (semana 9); pandas (semanas 5 y 6) |
| Herramientas | SQL Server, SSMS, Python 3, pandas, pyodbc, SQLAlchemy, Jupyter o VS Code |
| Instalación previa | ODBC Driver 18 for SQL Server y `pip install pyodbc sqlalchemy` |
| Metodología | Codificación en vivo + construcción de un pipeline en parejas |
| Evaluación de la semana | Práctica Semana 10 (5 pts) + hoja de presentación (0.5 pts) + foro |

# Objetivo de la semana

Que el estudiante **conecte Python con SQL Server, extraiga datos con consultas SQL a un DataFrame y combine ambas herramientas** en un flujo de análisis reproducible: extraer → transformar → reportar.

**Objetivos específicos:**

1. Conectarse a TelcoRD desde Python con `pyodbc` y con SQLAlchemy.
2. Traer el resultado de una consulta a pandas con `pd.read_sql`.
3. Usar parámetros (`?`) en lugar de pegar valores dentro del texto SQL.
4. Decidir qué trabajo hace SQL (filtrar, unir, agregar) y qué hace pandas (calcular, segmentar, graficar).
5. Guardar resultados en SQL Server con `DataFrame.to_sql`.
6. Organizar el flujo en funciones: un pipeline `extraer → resumir → reportar`.

**Indicadores de logro:**

- Ejecuta un notebook que se conecta a TelcoRD y produce una tabla y un gráfico.
- Explica por qué no se debe armar una consulta concatenando texto del usuario.
- Construye un pipeline de dos funciones que calcula la morosidad por sucursal.

# Agenda de la clase (3 horas)

| Tiempo | Bloque | Actividad | Técnica |
|---|---|---|---|
| 0:00 – 0:10 | Apertura | ¿SQL o Python? Las dos | Pregunta detonante |
| 0:10 – 0:40 | Bloque 1 | Conectarse a SQL Server desde Python | Codificación en vivo |
| 0:40 – 1:05 | Bloque 2 | `pd.read_sql` y consultas con parámetros | Codificación en vivo |
| 1:05 – 1:15 | Receso | | |
| 1:15 – 1:45 | Bloque 3 | Uso combinado: SQL extrae, pandas analiza | Codificación en vivo + parejas |
| 1:45 – 2:05 | Bloque 4 | Devolver resultados: `to_sql` y el pipeline | Codificación en vivo |
| 2:05 – 2:45 | Taller guiado | Pipeline de morosidad por sucursal | Parejas |
| 2:45 – 3:00 | Cierre | Quiz, ticket de salida, práctica y foro | Evaluación formativa |

# Desarrollo de la clase

## Apertura (10 min): ¿SQL o Python? Las dos

Recuerda la clase pasada: SQL respondió muy bien "cuánto se facturó por plan". Ahora pregunta: **"¿Y si quiero saber si los clientes nuevos se van más que los antiguos, y mostrarlo en un gráfico?"**

SQL es excelente para **filtrar, unir y resumir** datos dentro del servidor. Python es mejor para **cálculos a la medida, segmentaciones, gráficos y automatización**. En el trabajo real se usan juntos: SQL trae los datos justos y Python los convierte en un reporte.

## Bloque 1 (30 min): conectarse a SQL Server

Para hablar con SQL Server, Python necesita un **driver** (ODBC Driver 18) y una librería (`pyodbc`). La cadena de conexión dice a qué servidor, a qué base y cómo autenticarse.

{{code:s10_conexion}}

| Parte de la cadena | Significado |
|---|---|
| `DRIVER` | El driver instalado en la PC |
| `SERVER` | `localhost`, o `.\SQLEXPRESS` si instalaron Express |
| `DATABASE` | La base a la que nos conectamos |
| `Trusted_Connection=yes` | Usa el usuario de Windows (sin contraseña en el código) |
| `TrustServerCertificate=yes` | Acepta el certificado local de SQL Server |

Para `to_sql` y para evitar advertencias de pandas, se recomienda un **motor** de SQLAlchemy:

{{code:s10_sqlalchemy}}

> **Nota para el docente:** si `pyodbc.connect` falla con «Data source name not found», el driver no está instalado o el nombre no coincide. En PowerShell, `Get-OdbcDriver` lista los drivers instalados. Nunca escriban contraseñas dentro del notebook: con autenticación de Windows no hace falta.

## Bloque 2 (25 min): `pd.read_sql` y parámetros

`pd.read_sql(consulta, conexion)` ejecuta la consulta en SQL Server y devuelve un DataFrame. Todo lo aprendido en las semanas 5 y 6 aplica desde ahí.

{{code:s10_read_sql}}

Cuando la consulta depende de un valor (una provincia elegida por el usuario), se usan **parámetros**: el signo `?` marca el lugar y el valor va aparte, en `params`.

{{code:s10_params}}

- **Nunca** se arma la consulta pegando texto: `"... WHERE Provincia = '" + provincia + "'"`. Si alguien escribe `' OR 1=1 --`, la consulta cambia de significado. Eso se llama **inyección SQL**.
- Con parámetros, el driver envía el valor por separado y SQL Server lo trata siempre como dato, nunca como código.

**Comprueba la comprensión:** ¿qué ventaja tiene traer 120 filas ya filtradas y unidas desde SQL, en vez de traer las 4 tablas completas y unirlas en pandas? (Menos datos viajan por la red y el servidor hace el trabajo para el que está optimizado.)

## Bloque 3 (30 min): uso combinado

La pregunta de la apertura: **¿se van más los clientes nuevos o los antiguos?** SQL trae clientes y planes unidos; pandas calcula la antigüedad, la segmenta y obtiene la tasa de baja.

{{code:s10_analisis}}

**Lectura del resultado:** en prepago, la tasa de baja crece con la antigüedad (14.3 % → 22.7 % → 33.3 %). En pospago no hay una tendencia clara. Es un hallazgo para investigar la semana próxima, no una conclusión definitiva: hay pocos clientes en cada grupo.

Y en un gráfico, que es lo que verá el gerente:

{{code:s10_grafico}}

| Tarea | Mejor en SQL | Mejor en Python |
|---|---|---|
| Filtrar millones de filas | ✔ | |
| Unir tablas por llaves | ✔ | |
| Sumar y contar por grupos | ✔ | ✔ |
| Segmentar con reglas propias (`pd.cut`) | | ✔ |
| Gráficos y reportes | | ✔ |
| Automatizar y programar tareas | | ✔ |

**Actividad en parejas (5 min):** cambien los cortes de antigüedad a `[-1, 12, 24, 100]`. ¿Se mantiene la conclusión en prepago?

## Bloque 4 (20 min): devolver resultados y armar el pipeline

Los resultados también pueden volver a SQL Server para que otros (Power BI, otro analista) los consulten:

{{code:s10_to_sql}}

- `if_exists="replace"` borra y vuelve a crear la tabla; `"append"` agrega filas.
- Requiere el motor de SQLAlchemy (`motor`), no la conexión de `pyodbc`.

Un **pipeline** es el flujo completo organizado en funciones que se pueden volver a ejecutar cada mes, como en la semana 7:

{{code:s10_pipeline}}

# Taller guiado (40 min): pipeline de morosidad

**Consigna (en parejas).** A partir del pipeline anterior:

1. Agreguen a `extraer` un parámetro `periodo_desde` y úsenlo en un `WHERE f.Periodo >= ?`.
2. Agreguen una función `reportar(resumen, archivo)` que guarde el resultado en Excel y haga un gráfico de barras de la morosidad.
3. Ejecuten el pipeline para todo el semestre y solo para abril–junio. ¿Cambia la sucursal con más morosidad?
4. Escriban dos oraciones de conclusión para el gerente.

**Resultado esperado del semestre:** San Cristóbal Centro tiene la mayor morosidad (19.2 % de lo facturado está pendiente), y Puerto Plata Malecón la menor (6.7 %).

# Cierre (15 min)

- **Quiz en Moodle (5 preguntas):** cadena de conexión, `read_sql`, parámetros e inyección SQL, `to_sql`, qué hacer en SQL y qué en pandas.
- **Ticket de salida:** "Menciona una tarea de tu trabajo que harías con SQL y otra que harías con Python."
- **Presentación de la práctica y del foro.**

# Práctica Semana 10 (5 puntos)

Archivo: `practica-semana-10.ipynb`. Se entrega el notebook ejecutado (con salidas visibles), el Excel generado y el PDF con hoja de presentación (0.5 pts).

| # | Ejercicio | Puntos |
|---|---|---|
| 1 | Conexión a TelcoRD y prueba con `SELECT COUNT(*)` | 0.5 |
| 2 | Extraer clientes con plan y sucursal con `read_sql` | 0.75 |
| 3 | Consulta con parámetros: facturas de una provincia y un mes | 0.75 |
| 4 | Análisis combinado: ingreso promedio por cliente según tipo de plan y provincia | 1.0 |
| 5 | Gráfico con título y ejes rotulados | 0.75 |
| 6 | Pipeline `extraer → resumir → reportar` con conclusión escrita | 1.25 |

## Rúbrica

| Criterio | Peso | Excelente | Necesita mejorar |
|---|---|---|---|
| Funcionamiento | 40 % | El notebook corre de principio a fin sin errores | Celdas con errores o fuera de orden |
| Uso correcto de SQL y pandas | 35 % | SQL filtra y une; pandas calcula; usa parámetros | Trae tablas completas o concatena texto en la consulta |
| Comunicación | 25 % | Gráfico claro y conclusiones en lenguaje de negocio | Resultados sin explicación |

# Foro Semana 10: "¿Dónde termina SQL y empieza Python?"

**Aporte (antes del miércoles):** describe un proceso de tu trabajo o de un negocio conocido que combinaría una base de datos con un script de Python. ¿Qué haría cada uno?

**Réplica (dos, antes del domingo):** sugiere a un compañero qué parte de su proceso movería de Python a SQL, o al revés, y por qué.

# Errores comunes y cómo corregirlos

| Error | Por qué pasa | Cómo corregirlo |
|---|---|---|
| «Data source name not found» | El driver ODBC no está instalado o el nombre no coincide | Instalar ODBC Driver 18; revisar con `Get-OdbcDriver` |
| «Login failed» o error de certificado | Autenticación o cifrado | `Trusted_Connection=yes` y `TrustServerCertificate=yes` |
| `UserWarning: pandas only supports SQLAlchemy` | `read_sql` con conexión `pyodbc` directa | Es solo un aviso; con el motor de SQLAlchemy desaparece |
| Fechas como texto | El driver devolvió `str` | `parse_dates=["Periodo"]` en `read_sql` |
| `to_sql` falla con la conexión pyodbc | `to_sql` necesita un motor | Usar `create_engine(...)` |

# Glosario

- **Driver ODBC:** componente que permite a un programa comunicarse con una base de datos.
- **Cadena de conexión:** texto con el servidor, la base y el modo de autenticación.
- **Motor (engine):** objeto de SQLAlchemy que administra las conexiones.
- **Consulta parametrizada:** consulta con marcadores `?` cuyos valores se envían aparte.
- **Inyección SQL:** ataque que cambia una consulta metiendo código en un valor de texto.
- **Pipeline:** secuencia de pasos (extraer, transformar, cargar o reportar) que se puede repetir.

# Recursos recomendados

- Microsoft Learn: "Python SQL driver: pyodbc" y "Descarga de ODBC Driver for SQL Server".
- Documentación de pandas: `pandas.read_sql` y `DataFrame.to_sql`.
- Documentación de SQLAlchemy: "Microsoft SQL Server" (dialecto `mssql+pyodbc`).
