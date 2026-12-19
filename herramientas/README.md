# Herramientas

Scripts para producir el material siguiendo `REGLAS.md`.

| Script | Qué hace |
|---|---|
| `captura_codigo.py` | Ejecuta cada ejemplo de código y genera una captura tipo VS Code (tema oscuro, ventana de Windows) con su **salida real**. |
| `ejemplos_semana_XX.py` | Define los ejemplos de código de cada semana (archivo, código, código oculto de preparación). Genera `specs_sXX.json`. |
| `ilustraciones_s06_s07.py`, `ilustraciones_s08_s12.py` | Generan las ilustraciones de concepto (antes/después, flujos, comparaciones, modelo de datos) con los colores de la plantilla. |
| `generar_telcord.py` | Genera la base del curso: `semana-08/datos/crear_base_TelcoRD.sql` (T-SQL para SQL Server) y `TelcoRD.sqlite` (los mismos datos). |
| `telcord_sql.py` | Ejecuta T-SQL sobre la copia SQLite: traduce con sqlglot y emula lo que cambia los resultados (intercalación sin mayúsculas, `YEAR`/`MONTH`, `DATEDIFF`, `DECIMAL`, `INFORMATION_SCHEMA`). Lo usan las capturas tipo SSMS (`"kind": "sql"`) y `ConexionTSQL` para `pd.read_sql` en las semanas 10 y 11. |
| `plan_a_word.py` | Convierte `plan-de-clase-semana-XX.md` en Word con estilos nativos, tabla de contenido y el código y la salida reales en lugar de cada `{{code:ID}}`. |

## Uso

```bash
# una sola vez, en esta carpeta
npm i @fontsource/jetbrains-mono@5.0.20
pip install pandas==2.2.3 pygments playwright python-docx sqlglot matplotlib

# capturas de la semana 6
python ejemplos_semana_06.py                 # crea specs_s6.json
python captura_codigo.py specs_s6.json salida_s6/

# plan en Word
python plan_a_word.py ../programacion-ii/semana-06/plan-de-clase-semana-06.md specs_s6.json salida_s6/salidas.json ../programacion-ii/semana-06/plan-de-clase-semana-06.docx
```

Se usa pandas 2.2 porque es la versión que tienen los estudiantes (Anaconda/Colab); con pandas 3 cambian algunas salidas (`object` aparece como `str`).

**Semanas con SQL Server (8 a 11).** Este entorno no tiene SQL Server, así que las salidas se obtienen ejecutando el mismo T-SQL sobre `TelcoRD.sqlite` mediante `telcord_sql.py`. El código de conexión real (`pyodbc`, SQLAlchemy, `to_sql`) se muestra con `"run": false`. Antes de clase, conviene correr `crear_base_TelcoRD.sql` y las consultas en SSMS para confirmar.

## Curso de Power BI

| Script | Qué hace |
|---|---|
| `generar_distribuidora_rd.py` | Genera los datos ficticios del curso (Distribuidora Caribeña): Excel del modelo, CSV sucio, CSV mensuales y precios de la canasta. |
| `contenido_power_bi.py` | Fuente única del contenido de las 14 semanas, proyectos, foros, investigaciones y evaluación. |
| `generar_curso_power_bi.py` | Construye las presentaciones `.pptx` con la identidad ITLA (logo en `recursos/logo_itla.png`), las fichas, los planes (`.md` y `.docx` vía `plan_a_word.py`), prácticas, foros y preguntas. |

```bash
python generar_distribuidora_rd.py ../power-bi/datos
python generar_curso_power_bi.py ../power-bi
```
