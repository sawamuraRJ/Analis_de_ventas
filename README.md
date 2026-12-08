# Microsoft Sales and Profitability Analytics

Análisis de ingresos y rentabilidad operativa por segmento, con datos reales de Microsoft publicados gratuitamente en su informe anual FY2025. Cubre FY2023–FY2025 y usa millones de dólares estadounidenses.

> Microsoft publica sus reportes financieros de acceso público. La fuente no es un dataset con licencia abierta explícita. Los datos aquí son cifras anuales agregadas, no transacciones de clientes.

## Organización del repositorio

- `resultados/`: dashboard, archivo Excel e imágenes del trabajo.
- `codigo/`: scripts de generación y archivos de Power BI.
- `data/`: archivos CSV originales y procesados.
- `documentacion/`: metodología, fuente e insights.

## Entregables

- `data/raw/microsoft_segment_results.csv`: transcripción de cifras de segmentos del informe.
- `data/processed/`: datos tipados y tablas de soporte por producto/servicio, geografía y totales.
- `resultados/Excel/Sales_Profitability_Analytics.xlsx`: dashboard, datos y conciliaciones.
- `codigo/power_bi/PowerQuery_M.pq`: transformación M para importar el CSV.
- `codigo/power_bi/measures.dax.md`: medidas DAX y guía de modelo.
- `resultados/dashboard.html`: dashboard interactivo en navegador.
- `documentacion/business_insights.md`: conclusiones con sus límites.
- `documentacion/source_notes.md`: fuente, tratamiento y definiciones.
- `codigo/scripts/build_project.py`: genera las tablas de datos y sus validaciones de conciliación.
- `codigo/scripts/build_workbook.mjs`: genera el libro Excel.

## Preguntas analizadas

1. ¿Cómo evolucionan ingresos y utilidad operativa total?
2. ¿Qué segmento genera más utilidad operativa y cuál tiene el mayor margen?
3. ¿Qué segmento crece más rápido?
4. ¿Cómo cambia la mezcla de ingresos por producto/servicio y por geografía?

## Abrir el dashboard

Abre `resultados/dashboard.html` en un navegador moderno. El selector permite filtrar por ejercicio fiscal.

![Vista previa del dashboard](resultados/imagenes/dashboard_preview.png)

## Power BI

En Power BI Desktop importa `data/processed/microsoft_segment_results.csv`. Los archivos de ayuda están en `codigo/power_bi/`: adapta `PowerQuery_M.pq`, configura la ruta local del CSV, crea las relaciones descritas en `model_notes.md` y añade las medidas DAX.

## Reproducir

```powershell
python codigo/scripts/build_project.py
node codigo/scripts/build_workbook.mjs
```

El script de datos comprueba que los ingresos por segmento, producto/servicio y geografía concilien con los totales reportados en FY2023, FY2024 y FY2025.

## Fuente

Microsoft, [Annual Report FY2025](https://www.microsoft.com/investor/reports/ar25/), Note 18 — Segment Information and Geographic Data. La tabla presenta resultados comparativos recastados para FY2023–FY2025. Consulta `documentacion/source_notes.md` para metodología y limitaciones.
