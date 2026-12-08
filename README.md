# Microsoft Sales and Profitability Analytics

Análisis de ingresos y rentabilidad operativa por segmento, con datos reales de Microsoft publicados gratuitamente en su informe anual FY2025. Cubre FY2023–FY2025 y usa millones de dólares estadounidenses.

> Microsoft publica sus reportes financieros de acceso público. La fuente no es un dataset con licencia abierta explícita. Los datos aquí son cifras anuales agregadas, no transacciones de clientes.

## Entregables

- `data/raw/microsoft_segment_results.csv`: transcripción de cifras de segmentos del informe.
- `data/processed/`: datos tipados y tablas de soporte por producto/servicio, geografía y totales.
- `excel/Sales_Profitability_Analytics.xlsx`: dashboard, datos y conciliaciones.
- `images/dashboard_preview.png`: vista previa del dashboard de Excel.
- `power_bi/PowerQuery_M.pq`: transformación M para importar el CSV.
- `power_bi/measures.dax.md`: medidas DAX y guía de modelo.
- `dashboard.html`: dashboard interactivo en navegador.
- `documentation/business_insights.md`: conclusiones con sus límites.
- `documentation/source_notes.md`: fuente, tratamiento y definiciones.
- `scripts/build_project.py`: genera las tablas de datos y sus validaciones de conciliación.
- `scripts/build_workbook.mjs`: genera el libro Excel.

## Preguntas analizadas

1. ¿Cómo evolucionan ingresos y utilidad operativa total?
2. ¿Qué segmento genera más utilidad operativa y cuál tiene el mayor margen?
3. ¿Qué segmento crece más rápido?
4. ¿Cómo cambia la mezcla de ingresos por producto/servicio y por geografía?

## Abrir el dashboard

Abre `dashboard.html` en un navegador moderno. El selector permite filtrar por ejercicio fiscal.

![Dashboard de Excel](images/dashboard_preview.png)

## Power BI

La carpeta `power_bi/` incluye el modelo, las transformaciones M y las medidas DAX listas para montar el informe. En Power BI Desktop importa `data/processed/microsoft_segment_results.csv`, configura `SourceFile` en `PowerQuery_M.pq`, crea las relaciones descritas en `model_notes.md` y añade las medidas de `measures.dax.md`. El proyecto incluye dashboards funcionales en Excel y HTML; todavía no contiene un archivo `.pbix` nativo.

## Reproducir

```powershell
python scripts/build_project.py
node scripts/build_workbook.mjs
```

El script de datos comprueba que los ingresos por segmento, producto/servicio y geografía concilien con los totales reportados en FY2023, FY2024 y FY2025.

## Fuente

Microsoft, [Annual Report FY2025](https://www.microsoft.com/investor/reports/ar25/), Note 18 — Segment Information and Geographic Data. La tabla presenta resultados comparativos recastados para FY2023–FY2025. Consulta `documentation/source_notes.md` para metodología y limitaciones.
