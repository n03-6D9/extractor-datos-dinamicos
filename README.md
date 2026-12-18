# Extractor de Datos Dinámicos (JavaScript)

Script de automatización en Python y Playwright que navega por sitios web dinámicos (renderizados con JavaScript), extrae información paginada y genera un reporte limpio en Excel.

## Resultado Final (Vista previa en Excel)
<img width="980" height="748" alt="resultado-extraccion" src="https://github.com/user-attachments/assets/ddc164b0-3448-4cf8-8be3-7a0822c8eb96" />


## ¿Qué problema resuelve?
Permite extraer datos de páginas modernas que cargan su contenido con JavaScript (donde el scraping tradicional falla), automatizando la navegación y la limpieza de datos sin intervención manual.

## Datos extraídos y procesados
* **Cita / Texto** (limpio y ajustado)
* **Autor**
* **Etiquetas** (normalizadas en una sola columna)

## Tecnologías utilizadas
* **Python**
* **Playwright** (automatización de navegador y manejo de contenido dinámico)
* **Pandas** (limpieza de datos y exportación a `.xlsx`)
