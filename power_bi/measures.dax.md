# Medidas DAX (tabla FactSegment)

```DAX
Revenue (USD M) = SUM(FactSegment[Revenue_USD_Millions])
Cost of Revenue (USD M) = SUM(FactSegment[CostOfRevenue_USD_Millions])
Operating Expenses (USD M) = SUM(FactSegment[OperatingExpenses_USD_Millions])
Operating Income (USD M) = SUM(FactSegment[OperatingIncome_USD_Millions])
Operating Margin % = DIVIDE([Operating Income (USD M)], [Revenue (USD M)])
YoY Revenue % =
VAR PriorYearRevenue = CALCULATE([Revenue (USD M)], DATEADD(DimDate[Date], -1, YEAR))
RETURN DIVIDE([Revenue (USD M)] - PriorYearRevenue, PriorYearRevenue)
Revenue Share % = DIVIDE([Revenue (USD M)], CALCULATE([Revenue (USD M)], REMOVEFILTERS(DimSegment[Segment])))
Operating Income Share % = DIVIDE([Operating Income (USD M)], CALCULATE([Operating Income (USD M)], REMOVEFILTERS(DimSegment[Segment])))
```

`FactSegment[FiscalYearEnd]` debe ser Date y relacionarse con `DimDate[Date]`. Para que `DATEADD` funcione, DimDate debe marcarse como tabla de fechas y contener fechas diarias continuas.