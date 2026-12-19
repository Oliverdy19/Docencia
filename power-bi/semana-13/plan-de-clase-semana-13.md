---
title: "Semana 13: Power BI Service: publicación, seguridad y gobierno"
subtitle: "Power BI: de cero a analista BI · ITLA · Prof. Oliver Díaz Ynoa"
lang: es-DO
---

# Ficha de la sesión

| Elemento | Detalle |
|---|---|
| Nivel | Nivel 2: Avanzado |
| Semana | 13 de 14 |
| Duración | 3 horas (180 minutos), incluye receso de 10 minutos |
| Herramientas | Power BI Desktop (versión mensual más reciente, instalada desde Microsoft Store) y Power BI Service |
| Datos | Distribuidora Caribeña (datos ficticios de una distribuidora de víveres con 12 sucursales en RD) |
| Ritmo del taller Big Data | No aplica (contenido propio del curso) |
| Metodología | Demostración guiada + práctica en parejas + taller con un caso que atraviesa la clase |
| Evaluación de la semana | Práctica semana 13 (5 pts) + foro |

# Objetivo de la semana

**Objetivo general:** Publicar, compartir, actualizar y proteger informes en Power BI Service aplicando seguridad a nivel de fila.

**Objetivos específicos (Bloom):**

1. *Comprender:* Explicar áreas de trabajo, roles, aplicaciones y licencias (Free, Pro, Premium por usuario, Fabric).
2. *Aplicar:* Publicar un informe, crear un panel (dashboard) y una aplicación.
3. *Aplicar:* Configurar la actualización programada y la puerta de enlace cuando aplique.
4. *Aplicar:* Implementar seguridad a nivel de fila (RLS) estática y dinámica.
5. *Evaluar:* Proponer reglas de gobierno: certificación, etiquetas de confidencialidad y alertas.

# Agenda de la clase (3 horas)

| Tiempo | Bloque | Actividad | Técnica |
|---|---|---|---|
| 0:00 – 0:10 | Repaso | Interactividad avanzada | Preguntas rápidas |
| 0:10 – 0:35 | 01 · Power BI Service | Áreas de trabajo, roles, licencias | Exposición + recorrido |
| 0:35 – 1:00 | 02 · Publicar y compartir | Informe, panel, aplicación, Teams | Demostración |
| 1:00 – 1:20 | 03 · Actualización de datos | Programada, puerta de enlace, credenciales | Demostración |
| 1:20 – 1:30 | Receso |  |  |
| 1:30 – 2:00 | 04 · Seguridad y gobierno | RLS, etiquetas, certificación, alertas | Demostración + práctica |
| 2:00 – 2:45 | Taller guiado | RLS por sucursal y publicación | Práctica guiada |
| 2:45 – 3:00 | Cierre | Ticket y foro | Reflexión |

# Desarrollo de la clase

## Bloque 1: Power BI Service (25 min)

**Roles en un área de trabajo**

| Rol | Puede |
|---|---|
| Administrador | Todo, incluso agregar o quitar personas |
| Miembro | Publicar, editar y compartir contenido |
| Colaborador | Publicar y editar, pero no compartir |
| Visor | Solo ver e interactuar |

> Para compartir contenido con otros se necesita licencia Pro o capacidad Premium/Fabric.

**Comprobación:** ¿Qué diferencia hay entre un informe y un panel?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 2: Publicar y compartir (25 min)

**Del Desktop al usuario final:** Publicar desde Desktop → Área de trabajo → Informe + modelo semántico → Panel con iconos anclados → Aplicación para la audiencia

> La aplicación es la forma recomendada de distribuir informes a muchos usuarios.

**Comprobación:** ¿Cuándo se necesita una puerta de enlace?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 3: Actualización de datos (20 min)

**Mantener los datos al día**

- **Nube:** OneDrive, SharePoint, SQL en Azure: no necesitan puerta de enlace.
- **Local:** archivos en tu PC o SQL Server en la empresa: requieren puerta de enlace (gateway).
- **Programada:** modelo semántico › Configuración › Actualización programada (hasta 8 al día con Pro).
- **Alertas:** en un panel, las tarjetas pueden enviar alertas cuando superan un umbral.

**Comprobación:** ¿Qué hace USERPRINCIPALNAME()?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

## Bloque 4: Seguridad y gobierno (30 min)

**Seguridad a nivel de fila (RLS)**

```dax
// Modelado › Administrar roles › Rol: Gerente Sucursal
// Tabla Vendedores, expresión DAX (RLS dinámica):
[Correo] = USERPRINCIPALNAME ()

// RLS estática, rol: Región Norte (tabla Sucursales)
[Region] IN { "Cibao Norte", "Cibao Sur", "Cibao Nordeste" }
```

> Prueba con Modelado › Ver como; en el servicio, asigna personas a cada rol en Seguridad.

**Gobierno de datos**

- **Certificar y promocionar:** marca los modelos semánticos oficiales para evitar versiones paralelas.
- **Etiquetas de confidencialidad:** Público, General, Confidencial (Microsoft Purview).
- **Linaje:** vista de linaje del área de trabajo: de dónde viene cada dato.
- **Ley 172-13:** protección de datos personales en RD: publica solo lo necesario.

**Comprobación:** ¿Qué diferencia hay entre un informe y un panel?

> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.

# Taller guiado: RLS por sucursal y publicación

**Caso:** Cada gerente de sucursal debe ver solo sus datos.

1. Agrega a Vendedores una columna Correo de ejemplo.
2. Crea el rol Región Norte (RLS estática) y el rol Gerente Sucursal (RLS dinámica).
3. Prueba con Modelado › Ver como.
4. Publica en tu área de trabajo (cuenta institucional).
5. Ancla 3 visuales en un panel y crea una alerta en una tarjeta.
6. Configura la actualización programada (o documenta por qué no aplica).

**Resultado esperado:** Con Ver como › Región Norte, solo deben aparecer Santiago, Puerto Plata, La Vega y Duarte.

# Cierre

- **Preguntas rápidas:** las de la sección «Repaso» de [preguntas.md](preguntas.md).
- **Ticket de salida:** ¿Qué rol de seguridad necesita tu Proyecto Integrador II?
- **Frase de cierre:** «La confianza se construye con transparencia.» (Valor institucional ITLA)

# Práctica

Ver [practica-semana-13.md](practica-semana-13.md).

# Foro

**¿Quién debe ver qué?.** Propón la matriz de acceso de la Distribuidora Caribeña: gerencia general, gerentes de sucursal, vendedores y contabilidad. ¿Qué ve cada uno y por qué? Relaciónalo con la Ley 172-13.

# Errores comunes

- Un gerente ve los datos de todas las sucursales a pesar del RLS. ¿Qué revisarías?
- La actualización programada falla con un archivo en el escritorio. ¿Por qué?
- ¿Por qué compartir un informe por enlace público es un riesgo?

# Recursos

- Documentación oficial de Power BI: <https://learn.microsoft.com/power-bi/>
- Ruta de aprendizaje PL-300 en Microsoft Learn
- Datos del curso: carpeta `datos/` del repositorio
