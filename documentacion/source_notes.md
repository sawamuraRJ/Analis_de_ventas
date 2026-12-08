# Fuente y metodología

## Fuente primaria

Microsoft Corporation, Annual Report FY2025, Note 18 (Segment Information and Geographic Data), tablas de resultados de segmentos, ingresos por producto/servicio e ingresos geográficos.

- Informe: https://www.microsoft.com/investor/reports/ar25/
- Presentación de resultados FY2025: https://www.microsoft.com/en-us/investor/earnings/fy-2025-q4/segment-revenues
- Periodos: ejercicios fiscales finalizados el 30 de junio de 2023, 2024 y 2025.
- Unidad original: millones de dólares estadounidenses (USD millions).
- Cobertura: cifras anuales consolidadas y agregadas publicadas por Microsoft; 9 filas de segmento, 30 filas de producto/servicio y 6 filas geográficas.

## Preparación

Los valores se transcriben de las tablas oficiales de FY2025, que presentan importes comparativos para FY2023–FY2025 y explican que los periodos anteriores se recastaron para ajustarse a la estructura de segmentos de FY2025. El script `codigo/scripts/build_project.py` escribe CSV UTF-8 con cabeceras, mantiene importes como números enteros en millones de USD y comprueba que los totales por segmento, producto/servicio y geografía reconcilien con los ingresos y la utilidad operativa reportados. No se inventan transacciones ni se imputan datos.

## Definiciones y límites

- **Ingresos**: revenue reportado.
- **Costo de ingresos**: cost of revenue reportado.
- **Gastos operativos**: operating expenses reportados.
- **Utilidad operativa**: operating income reportado; es la medida de rentabilidad que Microsoft indica que usa su CODM para revisar los segmentos.
- **Margen operativo**: utilidad operativa / ingresos. Es un cálculo derivado de cifras reportadas.
- Las cifras de segmentos incluyen asignaciones corporativas y entre segmentos descritas por Microsoft.
- Los datos son agregados anuales: no permiten analizar pedidos, productos individuales, clientes ni tendencias mensuales.
- Los ingresos por producto/servicio y geografía no se publican con costos correspondientes; no se deben inferir márgenes de producto o región.
- Los informes son de acceso público gratuito. No se afirma que los documentos de Microsoft tengan una licencia abierta de reutilización; citar la fuente y verificar términos antes de redistribuir el informe original. Los CSV de este proyecto son una transcripción factual limitada con atribución a la fuente.
