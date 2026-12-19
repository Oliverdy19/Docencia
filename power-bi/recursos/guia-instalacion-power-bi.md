---
title: "Guía de instalación de Power BI Desktop"
subtitle: "Power BI: de cero a analista BI · ITLA · Prof. Oliver Díaz Ynoa"
lang: es-DO
---

# Objetivo

Instalar Power BI Desktop en tu computadora, comprobar que funciona y dejar listo el entorno de trabajo para la semana 1.

**Tiempo estimado:** 15 a 25 minutos. **Valor:** forma parte de la Práctica 1.

# 1. Revisa que tu equipo cumple los requisitos

| Requisito | Mínimo |
|---|---|
| Sistema operativo | Windows 10 o Windows 11 (64 bits). En Windows sobre ARM se necesita la actualización acumulativa 2025-09 (KB5065789). |
| Memoria | 2 GB disponibles; se recomiendan 4 GB o más. |
| Pantalla | 1440×900 o 1600×900 como mínimo. Escala de Windows al 100 % (Configuración › Sistema › Pantalla). |
| Procesador | 1 GHz, 64 bits (x64). |
| Componentes | .NET Framework 4.7.2 o superior, Microsoft Edge y Edge WebView2 (vienen con Windows 10/11 actualizado). |

> **¿Tienes Mac o Chromebook?** Power BI Desktop solo existe para Windows. Opciones: usar los laboratorios del ITLA, una máquina virtual con Windows (Parallels o UTM), o crear informes en el navegador con Power BI Service mientras consigues un equipo con Windows.

Fuente: Microsoft Learn, «Obtener Power BI Desktop», actualizado el 9 de octubre de 2026.

# 2. Instala Power BI Desktop

## Opción A (recomendada): Microsoft Store

1. Abre la **Microsoft Store** en Windows y busca **Power BI Desktop** (o entra a <https://aka.ms/pbidesktopstore>).
2. Pulsa **Obtener** o **Instalar**.
3. Espera a que termine y pulsa **Abrir**.

**Ventajas:** se actualiza sola cada mes, no pide permisos de administrador y abre en el idioma de tu Windows.

## Opción B: instalador del Centro de descargas

1. Entra a <https://www.microsoft.com/download/details.aspx?id=58494>.
2. Pulsa **Descargar** y elige **PBIDesktopSetup_x64.exe** (64 bits; la versión de 32 bits ya no tiene soporte).
3. Ejecuta el archivo, acepta los términos y pulsa **Instalar**. Necesitas permisos de administrador.

> **No instales las dos versiones a la vez.** Si ya tienes una, desinstálala antes de instalar la otra.

# 3. Primer arranque

1. Abre Power BI Desktop. La primera vez tarda un poco más.
2. Si te pide iniciar sesión, usa tu **cuenta institucional del ITLA** (la necesitarás en la semana 13 para publicar). Si no la tienes a mano, cierra la ventana: puedes trabajar sin iniciar sesión.
3. Ve a **Archivo › Opciones y configuración › Opciones** y revisa:
   - *Configuración regional (Archivo actual)*: **Español (República Dominicana)**.
   - *Carga de datos*: desmarca **Fecha y hora automáticas** para archivos nuevos (lo explicamos en la semana 6).

# 4. Descarga los datos del curso

Descarga la carpeta `datos` del curso (enlace en el aula virtual) y guárdala en `Documentos\PowerBI-ITLA\datos`. Contiene:

- `DistribuidoraCaribena.xlsx` — base principal del curso.
- `ventas_sucias.csv` — para practicar limpieza (semana 3).
- `ventas_mensuales\` — un archivo por mes (semana 2).
- `precios_canasta.csv` — para el Proyecto Integrador II.

# 5. Comprueba la instalación (evidencia)

1. En Power BI Desktop: **Inicio › Obtener datos › Libro de Excel** y abre `DistribuidoraCaribena.xlsx`.
2. Marca la hoja **Ventas** y pulsa **Cargar**.
3. Toma una **captura de pantalla completa** donde se vea Power BI Desktop con la tabla Ventas en el panel **Datos**.
4. Sube la captura a la tarea «Práctica 1» del aula virtual.

# Rúbrica de la evidencia

| Criterio | Excelente (1 pt) | Bueno (0.75) | En proceso (0.5) | No logrado (0) |
|---|---|---|---|---|
| Evidencia de instalación | Captura nítida de Power BI Desktop con la tabla Ventas cargada y el panel Datos visible | Captura clara, pero sin la tabla cargada | Captura borrosa o parcial | No entrega o no muestra Power BI Desktop |

# Problemas frecuentes

| Problema | Solución |
|---|---|
| Algunas ventanas no aparecen o se ven cortadas | Pon la escala de Windows al 100 % y reinicia Power BI. |
| «Se requiere WebView2» | Instala Microsoft Edge WebView2 Runtime desde el sitio de Microsoft y vuelve a abrir. |
| La Store no deja instalar (equipo del trabajo) | Usa la opción B o pide ayuda al área de TI. |
| Las fechas de los CSV salen como texto | En Power Query: Cambiar tipo › Usar configuración regional › Español (República Dominicana). |
| Mi computadora es muy lenta | Cierra el navegador mientras trabajas y usa los laboratorios del ITLA para el taller. |

# ¿Dudas?

Escríbelas en el foro **Dudas técnicas** del aula. Respuesta en menos de 24 horas en días laborables.
