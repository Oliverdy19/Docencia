---
title: "Semana 12: Informes interactivos avanzados"
subtitle: "Power BI: de cero a analista BI · ITLA · Prof. Oliver Díaz Ynoa"
lang: es-DO
---

# Ficha de la sesión

| Elemento | Detalle |
|---|---|
| Nivel | Nivel 2: Avanzado |
| Semana | 12 de 14 |
| Duración | 3 horas (180 minutos), incluye receso de 10 minutos |
| Herramientas | Power BI Desktop (versión mensual más reciente, instalada desde Microsoft Store) y Power BI Service |
| Datos | Distribuidora Caribeña (datos ficticios de una distribuidora de víveres con 12 sucursales en RD) |
| Ritmo del taller Big Data | No aplica (contenido propio del curso) |
| Metodología | Demostración guiada + práctica en parejas + taller con un caso que atraviesa la clase |
| Evaluación de la semana | Práctica semana 12 (5 pts) + foro + investigación |

# Objetivo de la semana

**Objetivo general:** Diseñar experiencias de informe avanzadas con navegación, obtención de detalles, información sobre herramientas y formato dinámico.

**Objetivos específicos (Bloom):**

1. *Aplicar:* Crear marcadores, botones y navegadores de página.
2. *Aplicar:* Configurar obtención de detalles (drillthrough) y páginas de información sobre herramientas.
3. *Aplicar:* Usar parámetros de hipótesis (what-if) y formato condicional con medidas.
4. *Crear:* Aplicar un tema JSON con la identidad visual del proyecto.
5. *Evaluar:* Revisar la accesibilidad del informe (contraste, texto alternativo, orden de tabulación).

# Agenda de la clase (3 horas)

| Tiempo | Bloque | Actividad | Técnica |
|---|---|---|---|
| 0:00 – 0:10 | Repaso | Modelado avanzado | Preguntas rápidas |
| 0:10 – 0:35 | 01 · Navegación | Marcadores, botones, navegador de páginas | Demostración + práctica |
| 0:35 – 1:00 | 02 · Detalle y tooltips | Drillthrough, páginas tooltip | Demostración + práctica |
| 1:00 – 1:25 | 03 · Escenarios y formato dinámico | What-if, formato condicional, títulos dinámicos | Demostración |
| 1:25 – 1:35 | Receso |  |  |
| 1:35 – 2:00 | 04 · Temas, accesibilidad y Copilot | JSON, contraste, Copilot en Power BI | Demostración |
| 2:00 – 2:45 | Taller guiado | Tablero navegable | Práctica guiada |
| 2:45 – 3:00 | Cierre | Ticket, práctica, foro e investigación 4 | Reflexión |

# Desarrollo de la clase

## Bloque 1: Navegación (25 min)

**Marcadores y botones**

- **Marcador:** guarda el estado de una página: filtros, visibilidad y obtención de detalles.
- **Panel Selección:** muestra u oculta objetos para crear vistas alternativas.
- **Botones:** Insertar › Botones › Acción: marcador, navegación de página, Atrás.
- **Navegador de páginas:** Insertar › Botones › Navegador: un menú que se actualiza solo.

**Comprobación:** ¿Qué guarda un marcador?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 2: Detalle y tooltips (25 min)

**Obtención de detalles (drillthrough):** Página Resumen → Clic derecho en Santiago → Obtener detalles › Detalle Sucursal → Página filtrada por Santiago → Botón Atrás

> En la página de detalle, arrastra el campo Provincia al pozo Obtención de detalles.

**Páginas de información sobre herramientas**

- **Qué son:** una mini página que aparece al pasar el mouse.
- **Cómo:** Formato de página › Información sobre herramientas: activado; tamaño Información sobre herramientas.
- **Usarla:** en el visual: Formato › Información sobre herramientas › Página: Tooltip Producto.
- **Ejemplo:** al pasar por una provincia, ver su tendencia mensual y el top 3 de productos.

**Comprobación:** ¿Qué diferencia hay entre obtener detalles (drill down) y drillthrough?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 3: Escenarios y formato dinámico (25 min)

**Parámetro de hipótesis y título dinámico**

```dax
// Modelado › Nuevo parámetro › Intervalo numérico: Aumento Precio (0 a 0.20)
Ventas Simuladas =
[Ventas sin ITBIS] * ( 1 + [Valor Aumento Precio] )

Titulo Dinámico =
"Ventas de " & SELECTEDVALUE ( Sucursales[Provincia], "todas las provincias" )
    & " · " & FORMAT ( [Total Ventas], "RD$#,0" )
```

> Usa la medida Titulo Dinámico en Formato › Título › fx (valor del campo).

**Comprobación:** ¿Para qué sirve un parámetro de hipótesis?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 4: Temas, accesibilidad y Copilot (25 min)

**Tema JSON con la identidad del curso**

```json
{
  "name": "ITLA Analítica",
  "dataColors": ["#002664", "#2E6FBF", "#7FA7D9",
                 "#F2A900", "#5B5B5B", "#BFD3EA"],
  "background": "#FFFFFF",
  "foreground": "#1F1F1F",
  "tableAccent": "#002664"
}
```

> Vista › Temas › Examinar temas › selecciona el archivo .json.

**Accesibilidad y Copilot**

- **Contraste:** texto oscuro sobre fondo claro; no depender solo del color (agrega iconos o etiquetas).
- **Texto alternativo:** cada visual con una descripción para lectores de pantalla.
- **Orden de tabulación:** panel Selección › Orden de tabulación.
- **Copilot:** si la licencia lo permite, resume páginas y sugiere visuales; siempre verifica sus números.

**Comprobación:** ¿Qué guarda un marcador?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

# Taller guiado: Tablero navegable

**Caso:** Convierte tu informe en una aplicación fácil de usar para la gerencia.

1. Crea una página Portada con un navegador de páginas.
2. Crea la página Detalle Sucursal con obtención de detalles por Provincia y botón Atrás.
3. Crea una página tooltip con la tendencia mensual y úsala en el mapa.
4. Agrega un parámetro Aumento Precio y la medida Ventas Simuladas.
5. Aplica el tema JSON ITLA Analítica y revisa el texto alternativo de cada visual.

**Resultado esperado:** Prueba el informe como usuario final: sin el panel de campos y con Ctrl + clic en los botones.

# Cierre

- **Preguntas rápidas:** las de la sección «Repaso» de [preguntas.md](preguntas.md).
- **Ticket de salida:** ¿Qué elemento interactivo agregarás a tu Proyecto Integrador II?
- **Frase de cierre:** «El diseño no es solo cómo se ve, es cómo funciona.» (Steve Jobs)

# Práctica

Ver [practica-semana-12.md](practica-semana-12.md).

# Foro

**Diseñar para quien decide.** ¿Qué necesita un gerente que solo tiene 2 minutos para mirar el informe? Describe la navegación ideal y qué quitarías.

# Investigación 4 · IA en Power BI: Copilot y ética de datos

Investiga qué puede hacer Copilot en Power BI hoy (fuentes oficiales de Microsoft), qué licencia requiere y qué riesgos tiene (alucinaciones, privacidad, sesgo). Relaciónalo con los valores del ITLA (integridad, ética, transparencia) y con la Ley 172-13 de protección de datos personales de RD. 3 páginas, APA.

# Errores comunes

- El botón Atrás no aparece en la página de detalle. ¿Qué falta?
- Un marcador cambia también la segmentación de Año y molesta al usuario. ¿Cómo lo evitas?
- ¿Por qué no basta el color rojo/verde para indicar un estado?

# Recursos

- Documentación oficial de Power BI: <https://learn.microsoft.com/power-bi/>
- Ruta de aprendizaje PL-300 en Microsoft Learn
- Datos del curso: carpeta `datos/` del repositorio
