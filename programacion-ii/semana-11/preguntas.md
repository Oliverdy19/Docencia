# Semana 11 — Preguntas para los estudiantes

Programación II · Análisis exploratorio de datos

## Repaso

1. ¿Cuáles son los pasos del ciclo de análisis exploratorio?
2. ¿Cuándo conviene reportar la mediana en lugar de la media?
3. ¿Qué gráfico usarías para ver la distribución de una variable? ¿Y para comparar una variable entre grupos? ¿Y para ver su evolución en el tiempo?
4. ¿Un valor atípico es siempre un error? Da un ejemplo de TelcoRD.
5. ¿Por qué un porcentaje debe acompañarse del número de casos?

## Predice la salida (sin ejecutar)

6. ```python
   import pandas as pd
   s = pd.Series([500, 600, 700, 800, 5000])
   print(s.mean(), s.median())
   ```
7. Con la misma serie: `q1 = 600` y `q3 = 800`. ¿Cuál es el límite superior según la regla del IQR y cuántos valores quedan por encima?
8. ```python
   x = pd.Series(["a", "a", "b"])
   y = pd.Series(["x", "y", "x"])
   print(pd.crosstab(x, y, normalize="index"))
   ```

## Lectura crítica

9. Un reporte dice: «Los clientes con facturas impagas se dan de baja el doble; por lo tanto, cobrar más rápido reducirá las bajas a la mitad.» ¿Qué está bien y qué está mal en esa conclusión? ¿Qué datos harían falta para comprobarla?

## Discusión (foro)

10. Comparte un gráfico de las noticias, redes sociales o tu trabajo que pueda llevar a una conclusión equivocada. Explica por qué y cómo lo harías honesto.

## Reto

11. Analiza si la morosidad cambia según la antigüedad del cliente. Usa grupos de antigüedad, muestra porcentaje y número de clientes por grupo, haz un gráfico y escribe dos conclusiones con una limitación.
