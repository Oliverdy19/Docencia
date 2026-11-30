# Semana 8 — Preguntas para los estudiantes

Programación II · Introducción a bases de datos y SQL

## Repaso

1. ¿Qué problema aparece cuando los mismos datos de clientes están copiados en varios archivos de Excel? ¿Cómo lo resuelve una base de datos?
2. ¿Qué diferencia hay entre SQL Server, SSMS y SQL?
3. ¿Qué es una llave primaria? ¿Por qué `Nombre` sería una mala llave primaria para la tabla Clientes?
4. En TelcoRD, `Clientes.IdPlan` es una llave foránea. ¿A qué columna apunta y qué impide?
5. ¿Por qué el monto de una factura se guarda como `DECIMAL(10,2)` y no como `NVARCHAR`?

## Predice el resultado (sin ejecutar)

La tabla `Planes` de TelcoRD tiene 6 filas: Prepago Básico (RD$350), Prepago Plus (RD$650), Pospago 10 GB (RD$1,200), Pospago 20 GB (RD$1,750), Pospago Ilimitado (RD$2,600) y Empresarial (RD$3,200).

6. ¿Qué devuelve esta consulta?
   ```sql
   SELECT TOP 3 NombrePlan, PrecioMensual
   FROM Planes
   ORDER BY PrecioMensual DESC;
   ```
7. ¿Cuántas filas devuelve?
   ```sql
   SELECT COLUMN_NAME, DATA_TYPE
   FROM INFORMATION_SCHEMA.COLUMNS
   WHERE TABLE_NAME = 'Planes';
   ```
8. La tabla `Planes` no tiene ningún plan con `IdPlan = 9`. ¿Qué pasa al ejecutar esto? ¿Por qué?
   ```sql
   INSERT INTO Clientes (IdCliente, Nombre, Provincia, FechaAlta, IdPlan, IdSucursal, Estado)
   VALUES (999, N'Ana Pérez', N'Santiago', '2026-07-01', 9, 3, N'Activo');
   ```

## Discusión (foro)

9. Piensa en un colmado que vende a crédito («fiao»). ¿Qué tablas necesitaría para controlar clientes, productos y cuentas por cobrar? Nombra la PK de cada una y una FK.

## Reto

10. Diseña la tabla `Recargas` (IdRecarga, IdCliente, Fecha, Monto, Canal). Escribe su `CREATE TABLE` con PK, FK hacia Clientes y un `CHECK` que impida montos menores o iguales a cero. Inserta tres recargas de prueba y comprueba que el `CHECK` funciona.
