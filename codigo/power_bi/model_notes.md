# Modelo Power BI

## Tablas

- **FactSegment**: importa `microsoft_segment_results.csv`, una fila por ejercicio y segmento.
- **DimDate**: calendario diario desde 2023-07-01 hasta 2025-06-30.
- **DimSegment**: lista distinta de segmentos de `FactSegment`.
- **FactProductRevenue**: `microsoft_product_revenue.csv`; ingresos por producto/servicio y año. No tiene costo ni utilidad asociados.
- **FactGeographyRevenue**: `microsoft_geography_revenue.csv`; ingresos por ubicación de clientes y año. No tiene costo ni utilidad asociados.

## Calendario DAX

```DAX
DimDate =
ADDCOLUMNS(
    CALENDAR(DATE(2023,7,1), DATE(2025,6,30)),
    "Fiscal Year", YEAR(EDATE([Date], 6)),
    "Fiscal Quarter", "Q" & ROUNDUP(MONTH(EDATE([Date], 6)) / 3, 0),
    "Month", FORMAT([Date], "MMM")
)
```

Marca `DimDate` como tabla de fechas usando `[Date]`. Crea relaciones 1:* desde `DimDate[Date]` a las fechas de cierre fiscal de cada tabla de hechos, y desde `DimSegment[Segment]` a `FactSegment[Segment]`. Como el hecho es anual, el registro de FY2025 lleva fecha 2025-06-30. No trates esos cierres como valores mensuales.

Para un modelo más simple, usa `FiscalYear` como eje categórico en vez de DimDate.
