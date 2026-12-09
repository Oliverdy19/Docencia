# Base de Datos II — Consultas y programación con T-SQL

**ITLA** · Facilitador: Oliver Díaz Ynoa · 14 semanas · 4 módulos + proyecto final · Clases de 3 horas
Herramientas: SQL Server 2025 y SQL Server Management Studio 22 · Base de ejemplo: **Northwind**

## Módulos

| Módulo | Nombre | Semanas |
|---|---|---|
| I | Fundamentos de SQL Server y consultas básicas | 1 a 3 |
| II | Consultas a varias tablas, funciones y modificación de datos | 4 a 6 |
| III | Consultas avanzadas | 7 a 9 |
| IV | Programación, transacciones y rendimiento | 10 a 12 |
| — | Proyecto final | 13 y 14 |

## Cronograma

| Semana | Módulo | Tema | Evaluación |
|---|---|---|---|
| 1 | I | Introducción a SQL Server y T-SQL (instalación, arquitectura, Northwind) | |
| 2 | I | SELECT, WHERE, ORDER BY, TOP y OFFSET-FETCH | |
| 3 | I | Tipos de datos y conversiones | Evaluación del Módulo I |
| 4 | II | JOINs (taller) | |
| 5 | II | Funciones integradas, GROUP BY y HAVING | |
| 6 | II | DML: INSERT, UPDATE, DELETE, MERGE | Evaluación del Módulo II |
| 7 | III | Subconsultas, CTE, vistas y funciones con valores de tabla | |
| 8 | III | Operadores de conjuntos, APPLY y funciones de ventana | |
| 9 | III | PIVOT/UNPIVOT, GROUPING SETS, ROLLUP y CUBE | Evaluación del Módulo III · asignación del proyecto |
| 10 | IV | Programación en T-SQL y procedimientos almacenados | |
| 11 | IV | TRY…CATCH y transacciones | |
| 12 | IV | Índices, planes de ejecución, metadatos y DMV | Evaluación del Módulo IV |
| 13 | Proyecto | Desarrollo del proyecto final | |
| 14 | Proyecto | Presentación del proyecto y cierre | Proyecto final |

## Estado del material

| Carpeta | Módulo | Tema | Plan | Presentación | Práctica | Preguntas |
|---|---|---|---|---|---|---|
| [semana-01](semana-01/) | I | Introducción a SQL Server | — | ✅ [Canva](https://www.canva.com/d/FWWkEnX01rh01WF) | — | — |
| [semana-02](semana-02/) | I | Consultas básicas | ✅ | ✅ [Canva](https://www.canva.com/d/4m_aBjpCrJwbdtG) | 📄 dentro del plan | — |
| [semana-03](semana-03/) | I | Tipos de datos | ✅ | ✅ [Canva](https://www.canva.com/d/Thb-OSu78-Na-JO) | 📄 dentro del plan | — |
| [semana-04](semana-04/) | II | JOINs | ✅ | ✅ [Canva](https://www.canva.com/d/VRuSFE04Y1pmYdf) | 📄 dentro del plan | — |
| [semana-05](semana-05/) | II | Funciones y agrupación | — | ✅ [Canva](https://www.canva.com/d/a-u3KbPmQ7iY0qJ) | — | — |
| [semana-06](semana-06/) | II | DML | — | — | — | — |
| [semana-07](semana-07/) | III | Subconsultas, CTE y vistas | — | — | — | — |
| [semana-08](semana-08/) | III | Conjuntos, APPLY y ventanas | — | — | — | — |
| [semana-09](semana-09/) | III | Pivoteo y agrupación avanzada | — | — | — | — |
| [semana-10](semana-10/) | IV | Programación y procedimientos | — | — | — | — |
| [semana-11](semana-11/) | IV | Errores y transacciones | — | — | — | — |
| [semana-12](semana-12/) | IV | Rendimiento y metadatos | — | — | — | — |
| [semana-13](semana-13/) | Proyecto | Desarrollo del proyecto | — | — | — | — |
| [semana-14](semana-14/) | Proyecto | Presentación y cierre | — | — | — | — |

✅ listo · 📄 existe pero no como archivo aparte · — falta

**Presentaciones.** Mismo estilo en todas: azul ITLA `#002664`/`#023776`, logo del ITLA y pie "© Oliver Diaz Ynoa". Las diapositivas traen recuadros "📷 ESPACIO PARA IMAGEN" con lo que hay que buscar. Cada semana cierra con una frase distinta en la diapositiva GRACIAS. No se usa Kahoot.

**Datos verificados.** Los conteos y resultados de Northwind que aparecen en el material se comprobaron ejecutando las consultas sobre una copia de la base oficial (`instnwnd.sql` de Microsoft): Order Details 2155, Orders 830, Customers 91, Products 77, Territories 53, EmployeeTerritories 49, Suppliers 29, Employees 9, Categories 8, Region 4, Shippers 3. Conviene correr las consultas en SSMS antes de la clase.

## Pendiente

- **Distribución de puntos según el tipo de asignatura.** Con los documentos de [`calidad-docente/`](../calidad-docente/) hay que definir cómo se reparten los puntos en materias prácticas y no prácticas, y cómo queda Base de Datos II. Referencia general del ITLA: Prácticas 40, Asignaciones 20, 1er Parcial 10, 2do Parcial 10, Final 20. Se trabajará más adelante.
- Pasar las prácticas que están dentro de los planes a archivos aparte y escribir el `preguntas.md` de cada semana.

## Evaluaciones

Las evaluaciones de módulo, sus claves y los solucionarios no se publican aquí mientras el repositorio sea público (ver `REGLAS.md`, sección 9).
