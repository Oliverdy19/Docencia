# Semana 9 — Preguntas para los estudiantes

Programación II · Consultas SQL para análisis

## Repaso

1. ¿En qué orden ejecuta SQL Server las cláusulas `SELECT`, `FROM`, `WHERE`, `GROUP BY`, `HAVING` y `ORDER BY`?
2. ¿Qué diferencia hay entre `WHERE` y `HAVING`? Da un ejemplo de cada uno con TelcoRD.
3. ¿Qué diferencia hay entre `COUNT(*)`, `COUNT(Columna)` y `COUNT(DISTINCT Columna)`?
4. ¿Por qué esta consulta da error en SQL Server y cómo se corrige?
   ```sql
   SELECT Provincia, Nombre, COUNT(*)
   FROM Clientes
   GROUP BY Provincia;
   ```

## Predice el resultado (sin ejecutar)

Usa esta tabla pequeña, `Ventas`:

| Sucursal | Monto |
|---|---|
| A | 100 |
| A | 300 |
| B | 50 |
| C | 200 |
| C | 200 |
| C | 100 |

5. ```sql
   SELECT Sucursal, COUNT(*) AS Ventas, SUM(Monto) AS Total
   FROM Ventas
   GROUP BY Sucursal
   HAVING SUM(Monto) >= 400
   ORDER BY Total DESC;
   ```
6. ```sql
   SELECT Sucursal, COUNT(*) AS Ventas, SUM(Monto) AS Total
   FROM Ventas
   WHERE Monto >= 100
   GROUP BY Sucursal;
   ```
7. ¿Qué filas devuelve `WHERE Monto BETWEEN 100 AND 200`? ¿Incluye los extremos?
8. La tabla `Planes` de TelcoRD tiene 2 planes prepago y 4 pospago. ¿Qué devuelve esta consulta?
   ```sql
   SELECT Tipo, COUNT(*) AS Planes
   FROM Planes
   GROUP BY Tipo
   HAVING COUNT(*) > 2;
   ```

## Discusión (foro)

9. Plantea una pregunta de negocio de tu trabajo o de un negocio conocido que se responda con `GROUP BY` y `JOIN`. Escribe la consulta sobre tablas inventadas y explica qué decisión ayudaría a tomar.

## Reto

10. Con TelcoRD: ¿qué porcentaje de lo facturado en cada mes quedó sin pagar? Devuelve el mes, lo facturado, lo pendiente y el porcentaje con dos decimales, ordenado por mes. Escribe una conclusión de dos líneas.
