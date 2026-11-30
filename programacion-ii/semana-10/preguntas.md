# Semana 10 — Preguntas para los estudiantes

Programación II · Integración de Python y SQL

## Repaso

1. ¿Qué necesita una computadora con Windows para que Python se conecte a SQL Server?
2. ¿Qué significan `Trusted_Connection=yes` y `TrustServerCertificate=yes` en la cadena de conexión?
3. ¿Qué es la inyección SQL? ¿Cómo la evitan las consultas con parámetros?
4. Menciona dos tareas que conviene hacer en SQL y dos que conviene hacer en pandas. Justifica.
5. ¿Qué diferencia hay entre `if_exists="replace"` y `if_exists="append"` en `to_sql`?

## Predice la salida (sin ejecutar)

6. ```python
   import pandas as pd
   meses = pd.Series([3, 10, 25, 6])
   print(pd.cut(meses, bins=[-1, 6, 18, 100],
                labels=["nuevo", "medio", "antiguo"]).tolist())
   ```
7. ```python
   df = pd.DataFrame({"tipo": ["Pre", "Pre", "Pos", "Pos", "Pos"],
                      "baja": [1, 0, 0, 0, 1]})
   print(df.groupby("tipo")["baja"].mean().mul(100))
   ```
8. ¿Cuál de estas dos líneas es segura y por qué?
   ```python
   # A
   pd.read_sql("SELECT * FROM Clientes WHERE Provincia = '" + provincia + "'", conexion)
   # B
   pd.read_sql("SELECT * FROM Clientes WHERE Provincia = ?", conexion, params=[provincia])
   ```

## Discusión (foro)

9. Describe un proceso de tu trabajo o de un negocio conocido que combinaría una base de datos con un script de Python. ¿Qué haría SQL, qué haría Python y cada cuánto se ejecutaría?

## Reto

10. Escribe una función `reporte_provincia(conexion, provincia)` que reciba una provincia, extraiga con una consulta parametrizada las facturas de sus clientes y devuelva un DataFrame con el total facturado y el porcentaje pendiente por mes. Pruébala con dos provincias y compara.
