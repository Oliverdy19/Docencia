"""Ejemplos de las semanas 8 (bases de datos y SQL) y 9 (consultas SQL). Genera specs_s8.json y specs_s9.json."""
import json

s8 = [
 {"id": "s8_create", "kind": "text", "lang": "tsql", "filename": "crear_base_TelcoRD.sql", "run": False, "font": 18, "code": """CREATE TABLE Clientes (
    IdCliente   INT           NOT NULL PRIMARY KEY,
    Nombre      NVARCHAR(80)  NOT NULL,
    Provincia   NVARCHAR(50)  NOT NULL,
    IdPlan      INT           NOT NULL REFERENCES Planes(IdPlan),
    IdSucursal  INT           NOT NULL REFERENCES Sucursales(IdSucursal),
    FechaAlta   DATE          NOT NULL,
    Estado      NVARCHAR(10)  NOT NULL
);"""},
 {"id": "s8_tablas", "kind": "sql", "filename": "SQLQuery1.sql", "code": """SELECT TABLE_NAME, TABLE_TYPE
FROM INFORMATION_SCHEMA.TABLES
ORDER BY TABLE_NAME;"""},
 {"id": "s8_esquema", "kind": "sql", "filename": "SQLQuery1.sql", "code": """SELECT COLUMN_NAME, DATA_TYPE,
       CHARACTER_MAXIMUM_LENGTH, IS_NULLABLE
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_NAME = 'Clientes'
ORDER BY ORDINAL_POSITION;"""},
 {"id": "s8_top", "kind": "sql", "filename": "SQLQuery1.sql", "width": 1250, "code": """SELECT TOP 5 *
FROM Clientes
ORDER BY IdCliente;"""},
 {"id": "s8_conteo", "kind": "sql", "filename": "SQLQuery1.sql", "code": """SELECT 'Sucursales' AS Tabla, COUNT(*) AS Filas FROM Sucursales
UNION ALL
SELECT 'Planes', COUNT(*) FROM Planes
UNION ALL
SELECT 'Clientes', COUNT(*) FROM Clientes
UNION ALL
SELECT 'Facturas', COUNT(*) FROM Facturas;"""},
 {"id": "s8_planes", "kind": "sql", "filename": "SQLQuery1.sql", "code": """SELECT *
FROM Planes;"""},
 {"id": "s8_relacion", "kind": "sql", "filename": "SQLQuery1.sql", "width": 1150, "code": """SELECT c.IdCliente, c.Nombre, c.IdPlan,
       p.NombrePlan, p.PrecioMensual
FROM Clientes AS c
JOIN Planes AS p ON p.IdPlan = c.IdPlan
WHERE c.IdCliente <= 5
ORDER BY c.IdCliente;"""},
]

s9 = [
 {"id": "s9_where", "kind": "sql", "filename": "SQLQuery1.sql", "max_out": 8, "code": """SELECT Nombre, Provincia, FechaAlta
FROM Clientes
WHERE Provincia = 'Santiago'
  AND Estado = 'Activo'
  AND FechaAlta >= '2025-01-01'
ORDER BY FechaAlta DESC;"""},
 {"id": "s9_between", "kind": "sql", "filename": "SQLQuery1.sql", "code": """SELECT NombrePlan, Tipo, PrecioMensual, GBIncluidos
FROM Planes
WHERE Tipo = 'Pospago'
  AND PrecioMensual BETWEEN 1500 AND 3000
ORDER BY PrecioMensual;"""},
 {"id": "s9_like", "kind": "sql", "filename": "SQLQuery1.sql", "max_out": 8, "code": """SELECT IdCliente, Nombre, Provincia
FROM Clientes
WHERE Provincia IN ('La Vega', 'Puerto Plata')
  AND Nombre LIKE 'J%'
ORDER BY IdCliente;"""},
 {"id": "s9_agregadas", "kind": "sql", "filename": "SQLQuery1.sql", "width": 1150, "code": """SELECT COUNT(*)                          AS Facturas,
       SUM(Monto)                        AS Total,
       CAST(AVG(Monto) AS DECIMAL(10,2)) AS Promedio,
       MIN(Monto)                        AS Minimo,
       MAX(Monto)                        AS Maximo
FROM Facturas
WHERE Periodo = '2026-06-01';"""},
 {"id": "s9_groupby", "kind": "sql", "filename": "SQLQuery1.sql", "code": """SELECT Provincia, COUNT(*) AS Clientes
FROM Clientes
WHERE Estado = 'Activo'
GROUP BY Provincia
ORDER BY Clientes DESC, Provincia;"""},
 {"id": "s9_having", "kind": "sql", "filename": "SQLQuery1.sql", "width": 1150, "code": """SELECT s.Nombre AS Sucursal,
       COUNT(*)      AS FacturasPendientes,
       SUM(f.Monto)  AS MontoPendiente
FROM Facturas AS f
JOIN Clientes AS c   ON c.IdCliente = f.IdCliente
JOIN Sucursales AS s ON s.IdSucursal = c.IdSucursal
WHERE f.Pagada = 0
GROUP BY s.Nombre
HAVING COUNT(*) >= 10
ORDER BY MontoPendiente DESC;"""},
 {"id": "s9_join", "kind": "sql", "filename": "SQLQuery1.sql", "width": 1150, "code": """SELECT p.NombrePlan,
       COUNT(DISTINCT f.IdCliente) AS Clientes,
       SUM(f.Monto)                AS Facturado
FROM Facturas AS f
JOIN Clientes AS c ON c.IdCliente = f.IdCliente
JOIN Planes   AS p ON p.IdPlan    = c.IdPlan
GROUP BY p.NombrePlan
ORDER BY Facturado DESC;"""},
 {"id": "s9_taller", "kind": "sql", "filename": "taller_semana_09.sql", "width": 1250, "font": 18, "code": """-- ¿Qué tipo de plan pierde más clientes?
SELECT p.Tipo,
       COUNT(*) AS Clientes,
       SUM(CASE WHEN c.Estado = 'Baja' THEN 1 ELSE 0 END) AS Bajas,
       CAST(100.0 * SUM(CASE WHEN c.Estado = 'Baja' THEN 1 ELSE 0 END)
            / COUNT(*) AS DECIMAL(5,2)) AS PorcentajeBaja
FROM Clientes AS c
JOIN Planes AS p ON p.IdPlan = c.IdPlan
GROUP BY p.Tipo
ORDER BY PorcentajeBaja DESC;"""},
]
json.dump(s8, open("specs_s8.json", "w"), ensure_ascii=False, indent=1)
json.dump(s9, open("specs_s9.json", "w"), ensure_ascii=False, indent=1)
