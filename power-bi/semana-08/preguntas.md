# Preguntas · Semana 8: DAX avanzado: contextos, iteradores y variables

> Solo las preguntas. Las respuestas se guardan fuera del repositorio (REGLAS.md, sección 9).

## Repaso

1. ¿Qué es la transición de contexto?
2. ¿Para qué sirve RELATED?
3. ¿Qué ventaja tienen las variables?

## Analiza el caso

1. SUMX(Ventas, Ventas[Cantidad] * Ventas[PrecioUnitario]) vs. SUM(Cantidad) * SUM(Precio): ¿cuál es correcta y por qué?
2. RANKX devuelve 1 en todas las filas. ¿Qué olvidaste?
3. ¿Qué diferencia hay entre FILTER(ALL(Productos), …) y KEEPFILTERS(…)?

## Discusión / foro

- ¿Es preferible una medida compleja o varias medidas pequeñas que se reutilizan?

## Reto para la casa

Calcula el porcentaje que representa cada provincia dentro de su región usando ALLEXCEPT.
