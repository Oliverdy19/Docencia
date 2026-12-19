# Datos del curso

Datos **ficticios** generados con semilla fija por [`herramientas/generar_distribuidora_rd.py`](../../herramientas/generar_distribuidora_rd.py). Cualquier parecido con empresas reales es coincidencia.

| Archivo | Contenido | Semanas |
|---|---|---|
| `DistribuidoraCaribena.xlsx` | Ventas (25,670 facturas, ene 2024 – nov 2026), Productos (30), Clientes (240), Sucursales (12 provincias), Vendedores (24), Metas mensuales | 1 a 13, Proyecto I |
| `ventas_sucias.csv` | Ventas de 2025 con errores típicos: 2 filas de encabezado del sistema, fechas en dos formatos, provincias mal escritas, precios con «RD$», cantidades vacías y 134 filas duplicadas (9,036 filas; 8,902 facturas únicas). Separador `;` | 3, 10 |
| `ventas_mensuales/` | 11 CSV (enero a noviembre de 2026; 7,793 filas en total) para el conector Carpeta | 2, 10 |
| `precios_canasta.csv` | Precio semanal de 10 productos de la canasta en 12 provincias (18,240 filas) | 9 a 14, Proyecto II |

Datos de referencia: total facturado RD$102,252,535.80 (con ITBIS); el ITBIS es 18 % y los víveres básicos (arroz, habichuelas, azúcar, pasta, café, leche, avena) están exentos.

El archivo `ventas-por-factura.csv` del Taller de Power BI también puede usarse en la semana 2.
