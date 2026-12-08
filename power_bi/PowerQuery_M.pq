// Power Query M: importa el CSV de segmentos. Reemplaza SourceFile por la ruta local.
let
    SourceFile = "C:\path\to\project\data\processed\microsoft_segment_results.csv",
    Source = Csv.Document(File.Contents(SourceFile), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers, {
        {"FiscalYear", Int64.Type}, {"FiscalYearEnd", type date}, {"Segment", type text},
        {"Revenue_USD_Millions", Int64.Type}, {"CostOfRevenue_USD_Millions", Int64.Type},
        {"OperatingExpenses_USD_Millions", Int64.Type}, {"OperatingIncome_USD_Millions", Int64.Type}
    }),
    TrimmedSegment = Table.TransformColumns(Types, {{"Segment", Text.Trim, type text}}),
    AddGrossProfit = Table.AddColumn(TrimmedSegment, "GrossProfit_USD_Millions", each [Revenue_USD_Millions] - [CostOfRevenue_USD_Millions], Int64.Type),
    AddOperatingMargin = Table.AddColumn(AddGrossProfit, "OperatingMargin", each if [Revenue_USD_Millions] = 0 then null else [OperatingIncome_USD_Millions] / [Revenue_USD_Millions], Percentage.Type)
in
    AddOperatingMargin
