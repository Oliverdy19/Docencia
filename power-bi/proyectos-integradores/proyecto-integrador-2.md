# Proyecto Integrador II · Observatorio de precios de la canasta básica

**Valor:** 20 puntos · **Equipos:** 2 a 3 personas · **Se asigna:** semana 9 · **Se presenta:** semana 14

## Contexto

La gerencia de compras necesita entender cómo han variado los precios de 10 productos de la canasta básica en 12 provincias desde 2024, para decidir dónde y cuándo comprar y cómo ajustar precios de venta.

## Datos

- precios_canasta.csv (precios semanales por provincia y producto, 2024–2026)
- DistribuidoraCaribena.xlsx (Sucursales y Ventas para cruzar con la demanda)
- Opcional: datos abiertos reales de Pro Consumidor, ONE o BCRD (citar la fuente)

## Requisitos

1. Parámetro RutaDatos y al menos una función personalizada en Power Query.
2. Modelo estrella: Precios (hechos), Producto, Provincia/Región y Calendario.
3. Medidas: precio promedio, variación % semanal, mensual e interanual, promedio móvil, ranking de provincias.
4. Página con drillthrough por producto, página tooltip y navegador de páginas.
5. Parámetro de campo o grupo de cálculo.
6. Publicación en Power BI Service con RLS por región y documento técnico (2 a 4 páginas).
7. Presentación de 10 minutos con 3 recomendaciones para compras.

## Hitos

| Semana | Hito |
|---|---|
| 9 | Asignación, equipos y preguntas de negocio |
| 10 | Avance 1: Power Query con parámetro y función |
| 12 | Avance 2: modelo, medidas e interactividad |
| 13 | Avance 3: publicación y RLS |
| 14 | Presentación final y entrega |

## Rúbrica

| Criterio | Pts | Nivel excelente |
|---|---|---|
| Preparación de datos | 3 | Parámetro, función, pasos claros y plegado considerado |
| Modelo | 3 | Estrella, granularidad correcta, calendario, sin relaciones ambiguas |
| DAX | 4 | Variaciones, inteligencia de tiempo, ranking; uso de variables |
| Diseño e interactividad | 4 | Navegación, drillthrough, tooltip, accesibilidad, storytelling |
| Publicación y seguridad | 3 | Publicado, RLS probado, documentación técnica |
| Presentación y defensa | 3 | Recomendaciones con evidencia, respuestas técnicas sólidas |

**Total: 20 puntos.** Cada criterio se califica en cuatro niveles: excelente (100 %), bueno (75 %), en proceso (50 %), no logrado (0 %).

## Entregables

- Archivo `.pbix` (o proyecto `.pbip`) con el nombre del equipo.
- Presentación (Canva o PowerPoint) con la plantilla ITLA.
- Documento técnico breve: preguntas de negocio, fuentes, pasos de Power Query, modelo, medidas y hallazgos.

## Ética e integridad

Los datos de la Distribuidora Caribeña son ficticios. Si usan datos reales, citen la fuente y no publiquen datos personales (Ley 172-13). Cada integrante debe poder explicar cualquier parte del proyecto.
