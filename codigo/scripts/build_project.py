from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
for output_dir in ("data/raw", "data/processed", "documentacion", "codigo/power_bi", "codigo/scripts", "resultados/Excel", "resultados/imagenes"):
    (ROOT / output_dir).mkdir(parents=True, exist_ok=True)

# Reported by Microsoft for fiscal years ended June 30. USD millions.
SEGMENTS = {
    2023: {
        "Productivity and Business Processes": (94151, 17202, 26875, 50074),
        "Intelligent Cloud": (72944, 24109, 20424, 28411),
        "More Personal Computing": (44820, 24552, 10230, 10038),
    },
    2024: {
        "Productivity and Business Processes": (106820, 19611, 27548, 59661),
        "Intelligent Cloud": (87464, 29611, 20040, 37813),
        "More Personal Computing": (50838, 24892, 13987, 11959),
    },
    2025: {
        "Productivity and Business Processes": (120810, 22422, 28615, 69773),
        "Intelligent Cloud": (106265, 40171, 21505, 44589),
        "More Personal Computing": (54649, 25238, 15245, 14166),
    },
}
PRODUCT_REVENUE = {
    2023: {
        "Server products and cloud services": 65007,
        "Microsoft 365 Commercial products and cloud services": 66949,
        "Gaming": 15466,
        "LinkedIn": 14989,
        "Windows and Devices": 17147,
        "Search and news advertising": 12125,
        "Dynamics products and cloud services": 5796,
        "Enterprise and partner services": 7900,
        "Microsoft 365 Consumer products and cloud services": 6417,
        "Other": 119,
    },
    2024: {
        "Server products and cloud services": 79828,
        "Microsoft 365 Commercial products and cloud services": 76969,
        "Gaming": 21503,
        "LinkedIn": 16372,
        "Windows and Devices": 17026,
        "Search and news advertising": 12306,
        "Dynamics products and cloud services": 6831,
        "Enterprise and partner services": 7594,
        "Microsoft 365 Consumer products and cloud services": 6648,
        "Other": 45,
    },
    2025: {
        "Server products and cloud services": 98435,
        "Microsoft 365 Commercial products and cloud services": 87767,
        "Gaming": 23455,
        "LinkedIn": 17812,
        "Windows and Devices": 17314,
        "Search and news advertising": 13878,
        "Dynamics products and cloud services": 7827,
        "Enterprise and partner services": 7760,
        "Microsoft 365 Consumer products and cloud services": 7404,
        "Other": 72,
    },
}
GEOGRAPHY = {
    2023: {"United States": 106744, "Other countries": 105171},
    2024: {"United States": 124704, "Other countries": 120418},
    2025: {"United States": 144546, "Other countries": 137178},
}
TOTALS = {
    2023: (211915, 65863, 57529, 88523),
    2024: (245122, 74114, 61575, 109433),
    2025: (281724, 87831, 65365, 128528),
}


def write_csv(path: Path, rows: list[dict], columns: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=columns)
        w.writeheader()
        w.writerows(rows)


segment_rows = []
for year, groups in SEGMENTS.items():
    for name, (revenue, cost, opex, income) in groups.items():
        segment_rows.append({
            "FiscalYear": year,
            "FiscalYearEnd": f"{year}-06-30",
            "Segment": name,
            "Revenue_USD_Millions": revenue,
            "CostOfRevenue_USD_Millions": cost,
            "OperatingExpenses_USD_Millions": opex,
            "OperatingIncome_USD_Millions": income,
        })

product_rows = [{"FiscalYear": y, "ProductService": p, "Revenue_USD_Millions": v}
                for y, d in PRODUCT_REVENUE.items() for p, v in d.items()]
geography_rows = [{"FiscalYear": y, "Geography": g, "Revenue_USD_Millions": v}
                  for y, d in GEOGRAPHY.items() for g, v in d.items()]
annual_rows = [{"FiscalYear": y, "Revenue_USD_Millions": t[0],
                "CostOfRevenue_USD_Millions": t[1], "OperatingExpenses_USD_Millions": t[2],
                "OperatingIncome_USD_Millions": t[3]} for y, t in TOTALS.items()]

for year in TOTALS:
    assert sum(v[0] for v in SEGMENTS[year].values()) == TOTALS[year][0]
    assert sum(v[3] for v in SEGMENTS[year].values()) == TOTALS[year][3]
    assert sum(PRODUCT_REVENUE[year].values()) == TOTALS[year][0]
    assert sum(GEOGRAPHY[year].values()) == TOTALS[year][0]

write_csv(ROOT / "data/raw/microsoft_segment_results.csv", segment_rows, list(segment_rows[0]))
write_csv(ROOT / "data/processed/microsoft_segment_results.csv", segment_rows, list(segment_rows[0]))
write_csv(ROOT / "data/processed/microsoft_annual_totals.csv", annual_rows, list(annual_rows[0]))
write_csv(ROOT / "data/processed/microsoft_product_revenue.csv", product_rows, list(product_rows[0]))
write_csv(ROOT / "data/processed/microsoft_geography_revenue.csv", geography_rows, list(geography_rows[0]))

(ROOT / "documentacion").mkdir(exist_ok=True)
(ROOT / "documentacion/source_notes.md").write_text("""# Fuente y metodología\n\n## Fuente primaria\n\nMicrosoft Corporation, Annual Report FY2025, Note 18 (Segment Information and Geographic Data), tablas de resultados de segmentos, ingresos por producto/servicio e ingresos geográficos.\n\n- Informe: https://www.microsoft.com/investor/reports/ar25/\n- Presentación de resultados FY2025: https://www.microsoft.com/en-us/investor/earnings/fy-2025-q4/segment-revenues\n- Periodos: ejercicios fiscales finalizados el 30 de junio de 2023, 2024 y 2025.\n- Unidad original: millones de dólares estadounidenses (USD millions).\n- Cobertura: cifras anuales consolidadas y agregadas publicadas por Microsoft; 9 filas de segmento, 30 filas de producto/servicio y 6 filas geográficas.\n\n## Preparación\n\nLos valores se transcriben de las tablas oficiales de FY2025, que presentan importes comparativos para FY2023–FY2025 y explican que los periodos anteriores se recastaron para ajustarse a la estructura de segmentos de FY2025. El script `codigo/scripts/build_project.py` escribe CSV UTF-8 con cabeceras, mantiene importes como números enteros en millones de USD y comprueba que los totales por segmento, producto/servicio y geografía reconcilien con los ingresos y la utilidad operativa reportados. No se inventan transacciones ni se imputan datos.\n\n## Definiciones y límites\n\n- **Ingresos**: revenue reportado.\n- **Costo de ingresos**: cost of revenue reportado.\n- **Gastos operativos**: operating expenses reportados.\n- **Utilidad operativa**: operating income reportado; es la medida de rentabilidad que Microsoft indica que usa su CODM para revisar los segmentos.\n- **Margen operativo**: utilidad operativa / ingresos. Es un cálculo derivado de cifras reportadas.\n- Las cifras de segmentos incluyen asignaciones corporativas y entre segmentos descritas por Microsoft.\n- Los datos son agregados anuales: no permiten analizar pedidos, productos individuales, clientes ni tendencias mensuales.\n- Los ingresos por producto/servicio y geografía no se publican con costos correspondientes; no se deben inferir márgenes de producto o región.\n- Los informes son de acceso público gratuito. No se afirma que los documentos de Microsoft tengan una licencia abierta de reutilización; citar la fuente y verificar términos antes de redistribuir el informe original. Los CSV de este proyecto son una transcripción factual limitada con atribución a la fuente.\n""", encoding="utf-8")

measure_lines = [
    "# Medidas DAX (tabla FactSegment)",
    "",
    "```DAX",
    "Revenue (USD M) = SUM(FactSegment[Revenue_USD_Millions])",
    "Cost of Revenue (USD M) = SUM(FactSegment[CostOfRevenue_USD_Millions])",
    "Operating Expenses (USD M) = SUM(FactSegment[OperatingExpenses_USD_Millions])",
    "Operating Income (USD M) = SUM(FactSegment[OperatingIncome_USD_Millions])",
    "Operating Margin % = DIVIDE([Operating Income (USD M)], [Revenue (USD M)])",
    "YoY Revenue % =",
    "VAR PriorYearRevenue = CALCULATE([Revenue (USD M)], DATEADD(DimDate[Date], -1, YEAR))",
    "RETURN DIVIDE([Revenue (USD M)] - PriorYearRevenue, PriorYearRevenue)",
    "Revenue Share % = DIVIDE([Revenue (USD M)], CALCULATE([Revenue (USD M)], REMOVEFILTERS(DimSegment[Segment])))",
    "Operating Income Share % = DIVIDE([Operating Income (USD M)], CALCULATE([Operating Income (USD M)], REMOVEFILTERS(DimSegment[Segment])))",
    "```", "",
    "`FactSegment[FiscalYearEnd]` debe ser Date y relacionarse con `DimDate[Date]`. Para que `DATEADD` funcione, DimDate debe marcarse como tabla de fechas y contener fechas diarias continuas.",
]
(ROOT / "codigo/power_bi/measures.dax.md").write_text("\n".join(measure_lines), encoding="utf-8")

(ROOT / "codigo/power_bi/PowerQuery_M.pq").write_text('''// Power Query M: importa el CSV de segmentos. Reemplaza SourceFile por la ruta local.\nlet\n    SourceFile = "C:\\path\\to\\project\\data\\processed\\microsoft_segment_results.csv",\n    Source = Csv.Document(File.Contents(SourceFile), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),\n    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),\n    Types = Table.TransformColumnTypes(Headers, {\n        {"FiscalYear", Int64.Type}, {"FiscalYearEnd", type date}, {"Segment", type text},\n        {"Revenue_USD_Millions", Int64.Type}, {"CostOfRevenue_USD_Millions", Int64.Type},\n        {"OperatingExpenses_USD_Millions", Int64.Type}, {"OperatingIncome_USD_Millions", Int64.Type}\n    }),\n    TrimmedSegment = Table.TransformColumns(Types, {{"Segment", Text.Trim, type text}}),\n    AddGrossProfit = Table.AddColumn(TrimmedSegment, "GrossProfit_USD_Millions", each [Revenue_USD_Millions] - [CostOfRevenue_USD_Millions], Int64.Type),\n    AddOperatingMargin = Table.AddColumn(AddGrossProfit, "OperatingMargin", each if [Revenue_USD_Millions] = 0 then null else [OperatingIncome_USD_Millions] / [Revenue_USD_Millions], Percentage.Type)\nin\n    AddOperatingMargin\n''', encoding="utf-8")

# Results for narrative and web dashboard.
fy25 = TOTALS[2025]
fy24 = TOTALS[2024]
growth = fy25[0] / fy24[0] - 1
margin25 = fy25[3] / fy25[0]
segment_margins25 = {k: v[3] / v[0] for k, v in SEGMENTS[2025].items()}
segment_growth25 = {k: SEGMENTS[2025][k][0] / SEGMENTS[2024][k][0] - 1 for k in SEGMENTS[2025]}
lines = [
    "# Hallazgos ejecutivos",
    "",
    "## FY2025",
    "",
    f"- Microsoft reportó ingresos por **${fy25[0]:,} millones**, {growth:.1%} más que en FY2024.",
    f"- La utilidad operativa llegó a **${fy25[3]:,} millones** y el margen operativo fue **{margin25:.1%}**.",
    f"- Productivity and Business Processes registró el mayor margen operativo entre los segmentos (**{segment_margins25['Productivity and Business Processes']:.1%}**) y el mayor ingreso operativo (**${SEGMENTS[2025]['Productivity and Business Processes'][3]:,} millones**).",
    f"- Intelligent Cloud tuvo el crecimiento de ingresos más rápido entre FY2024 y FY2025 (**{segment_growth25['Intelligent Cloud']:.1%}**), acompañado de un aumento de 36% en costo de ingresos frente a 21% en ingresos, según la discusión del informe.",
    f"- More Personal Computing generó **${SEGMENTS[2025]['More Personal Computing'][3]:,} millones** de utilidad operativa, con margen de **{segment_margins25['More Personal Computing']:.1%}**.",
    "",
    "## Lectura y límites",
    "",
    "El segmento Intelligent Cloud amplió ingresos y utilidad operativa, aunque su costo de ingresos creció más deprisa que sus ingresos durante FY2025. Microsoft atribuye la presión en margen bruto de nube al escalamiento de infraestructura de IA. La medida aquí comparada es margen operativo del segmento, que también incorpora gastos operativos asignados.",
    "",
    "Las cifras son anuales, están expresadas en millones de USD y describen segmentos contables, no productos individuales. La clasificación histórica fue recastada por Microsoft para mantener comparabilidad con FY2025. No se atribuyen márgenes a productos o regiones porque la empresa no publica sus costos correspondientes.",
]
(ROOT / "documentacion/business_insights.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

payload = {
    "annual": annual_rows,
    "segments": segment_rows,
    "products": product_rows,
    "geography": geography_rows,
}
(ROOT / "codigo/scripts/dashboard_data.json").write_text(json.dumps(payload), encoding="utf-8")

dashboard = r'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Microsoft | Ventas y rentabilidad</title><style>
:root{--navy:#172554;--blue:#2563eb;--teal:#0f766e;--ink:#172033;--muted:#64748b;--line:#e2e8f0;--bg:#f8fafc}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 "Segoe UI",Arial,sans-serif}main{max-width:1200px;margin:34px auto;padding:0 24px}.top{display:flex;justify-content:space-between;align-items:center;gap:20px;border-bottom:1px solid var(--line);padding-bottom:20px}.eyebrow{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}h1{font-size:28px;margin:4px 0;color:var(--navy)}p{margin:4px 0;color:var(--muted)}select{padding:10px 14px;border:1px solid var(--line);border-radius:8px;background:white;font-size:15px}.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:22px 0}.card,.panel{background:white;border:1px solid var(--line);border-radius:12px;padding:18px;box-shadow:0 2px 8px #0f172a08}.label{color:var(--muted);font-size:13px}.value{font-size:25px;font-weight:650;color:var(--navy);margin-top:4px}.small{font-size:12px;color:var(--muted)}.charts{display:grid;grid-template-columns:1fr 1fr;gap:14px}.panel h2{font-size:17px;margin:0 0 10px;color:var(--navy)}.panel svg{width:100%;height:auto;display:block}.full{margin-top:14px}.table{width:100%;border-collapse:collapse;margin-top:10px}.table th,.table td{text-align:left;padding:10px;border-bottom:1px solid var(--line)}.table th{font-size:12px;color:var(--muted);font-weight:600}.table td:nth-child(n+2),.table th:nth-child(n+2){text-align:right}.note{margin-top:16px;font-size:12px;color:var(--muted)}@media(max-width:760px){.grid{grid-template-columns:repeat(2,1fr)}.charts{grid-template-columns:1fr}.top{align-items:flex-start;flex-direction:column}.value{font-size:21px}}
</style></head><body><main>
<header class="top"><div><div class="eyebrow">Microsoft Corporation · FY2023–FY2025</div><h1>Ventas y rentabilidad operativa</h1><p>Resultados anuales reportados por segmento · USD millones</p></div><label>Ejercicio fiscal <select id="year"><option>2025</option><option>2024</option><option>2023</option></select></label></header>
<section class="grid" id="kpis"></section><section class="charts"><article class="panel"><h2>Ingresos y utilidad por segmento</h2><div id="segments"></div></article><article class="panel"><h2>Tendencia anual de ingresos y utilidad operativa</h2><div id="trend"></div></article></section>
<article class="panel full"><h2>Ingresos por producto y servicio</h2><div id="products"></div></article>
<p class="note">Fuente: Microsoft Annual Report FY2025, Note 18. Microsoft recastó FY2023 y FY2024 para mantener consistencia con la estructura de segmentos FY2025. El margen operativo se calcula como utilidad operativa / ingresos. No hay costos de producto o geografía publicados para atribuir margen a esas dimensiones.</p>
</main><script>
const D=__DATA__;
const fmt=n=>'$'+Math.round(n).toLocaleString('en-US')+'M';
const pct=n=>(n*100).toFixed(1)+'%';
function svgBar(rows,year){let w=520,h=240,left=190,right=52,top=12,row=65,max=Math.max(...rows.map(x=>x.Revenue_USD_Millions));let s=`<svg viewBox="0 0 ${w} ${h}" role="img" aria-label="Ingresos y utilidad por segmento">`;rows.forEach((x,i)=>{let y=top+i*row;let rev=x.Revenue_USD_Millions,inc=x.OperatingIncome_USD_Millions,bw=(w-left-right)*rev/max,iw=(w-left-right)*inc/max;s+=`<text x="${left-10}" y="${y+18}" text-anchor="end" fill="#334155" font-size="12">${x.Segment}</text><rect x="${left}" y="${y}" width="${bw}" height="20" rx="4" fill="#2563eb"/><text x="${left+bw+6}" y="${y+15}" fill="#334155" font-size="11">${fmt(rev)}</text><rect x="${left}" y="${y+26}" width="${iw}" height="14" rx="4" fill="#0f766e"/><text x="${left+iw+6}" y="${y+38}" fill="#334155" font-size="10">${fmt(inc)} · ${pct(inc/rev)}</text>`});return s+'<text x="'+left+'" y="232" fill="#64748b" font-size="11">Ingresos (azul) · utilidad operativa y margen (verde)</text></svg>'}
function svgTrend(){let years=D.annual, w=520,h=240,l=58,r=15,t=20,b=35,max=Math.max(...years.map(x=>x.Revenue_USD_Millions))*1.08;let pts=years.map((x,i)=>[l+i*(w-l-r)/(years.length-1),h-b-(x.Revenue_USD_Millions/max)*(h-t-b)]);let op=years.map((x,i)=>[pts[i][0],h-b-(x.OperatingIncome_USD_Millions/max)*(h-t-b)]);let s=`<svg viewBox="0 0 ${w} ${h}">`;[0,.25,.5,.75,1].forEach(k=>{let y=h-b-k*(h-t-b);s+=`<line x1="${l}" y1="${y}" x2="${w-r}" y2="${y}" stroke="#e2e8f0"/><text x="${l-8}" y="${y+4}" text-anchor="end" fill="#64748b" font-size="10">${Math.round(max*k/1000)}B</text>`});for(const [arr,color,label] of [[pts,'#2563eb','Ingresos'],[op,'#0f766e','Utilidad operativa']]){s+=`<polyline fill="none" stroke="${color}" stroke-width="3" points="${arr.map(p=>p.join(',')).join(' ')}"/>`;arr.forEach((p,i)=>s+=`<circle cx="${p[0]}" cy="${p[1]}" r="4" fill="${color}"/><text x="${p[0]}" y="${h-10}" text-anchor="middle" fill="#64748b" font-size="11">FY${years[i].FiscalYear}</text>`)}s+=`<text x="${l}" y="14" fill="#2563eb" font-size="11">● Ingresos</text><text x="${l+100}" y="14" fill="#0f766e" font-size="11">● Utilidad operativa</text></svg>`;return s}
function render(){let y=+document.getElementById('year').value;let a=D.annual.find(x=>x.FiscalYear===y), seg=D.segments.filter(x=>x.FiscalYear===y);let margin=a.OperatingIncome_USD_Millions/a.Revenue_USD_Millions;let prior=D.annual.find(x=>x.FiscalYear===y-1);let growth=prior?a.Revenue_USD_Millions/prior.Revenue_USD_Millions-1:null;let cards=[['Ingresos',fmt(a.Revenue_USD_Millions)],['Utilidad operativa',fmt(a.OperatingIncome_USD_Millions)],['Margen operativo',pct(margin)],['Crecimiento de ingresos',growth===null?'n/d':pct(growth)]];document.getElementById('kpis').innerHTML=cards.map(c=>`<article class="card"><div class="label">${c[0]}</div><div class="value">${c[1]}</div><div class="small">FY${y} · USD millones</div></article>`).join('');document.getElementById('segments').innerHTML=svgBar(seg,y);document.getElementById('trend').innerHTML=svgTrend();let p=D.products.filter(x=>x.FiscalYear===y).sort((a,b)=>b.Revenue_USD_Millions-a.Revenue_USD_Millions);document.getElementById('products').innerHTML=`<table class="table"><thead><tr><th>Producto o servicio</th><th>Ingresos FY${y}</th><th>Participación</th></tr></thead><tbody>${p.map(x=>`<tr><td>${x.ProductService}</td><td>${fmt(x.Revenue_USD_Millions)}</td><td>${pct(x.Revenue_USD_Millions/a.Revenue_USD_Millions)}</td></tr>`).join('')}</tbody></table>`}document.getElementById('year').addEventListener('change',render);render();
</script></body></html>'''.replace("__DATA__", json.dumps(payload, ensure_ascii=False))
(ROOT / "resultados/dashboard.html").write_text(dashboard, encoding="utf-8")

(ROOT / "README.md").write_text("""# Microsoft Sales and Profitability Analytics\n\nAnálisis de ingresos y rentabilidad operativa por segmento, con datos reales de Microsoft publicados gratuitamente en su informe anual FY2025. Cubre FY2023–FY2025 y usa millones de dólares estadounidenses.\n\n> Microsoft publica sus reportes financieros de acceso público. La fuente no es un dataset con licencia abierta explícita. Los datos aquí son cifras anuales agregadas, no transacciones de clientes.\n\n## Organización del repositorio\n\n- `resultados/`: dashboard, archivo Excel e imágenes del trabajo.\n- `codigo/`: scripts de generación y archivos de Power BI.\n- `data/`: archivos CSV originales y procesados.\n- `documentacion/`: metodología, fuente e insights.\n\n## Entregables\n\n- `data/raw/microsoft_segment_results.csv`: transcripción de cifras de segmentos del informe.\n- `data/processed/`: datos tipados y tablas de soporte por producto/servicio, geografía y totales.\n- `resultados/Excel/Sales_Profitability_Analytics.xlsx`: dashboard, datos y conciliaciones.\n- `codigo/power_bi/PowerQuery_M.pq`: transformación M para importar el CSV.\n- `codigo/power_bi/measures.dax.md`: medidas DAX y guía de modelo.\n- `resultados/dashboard.html`: dashboard interactivo en navegador.\n- `documentacion/business_insights.md`: conclusiones con sus límites.\n- `documentacion/source_notes.md`: fuente, tratamiento y definiciones.\n- `codigo/scripts/build_project.py`: genera las tablas de datos y sus validaciones de conciliación.\n- `codigo/scripts/build_workbook.mjs`: genera el libro Excel.\n\n## Preguntas analizadas\n\n1. ¿Cómo evolucionan ingresos y utilidad operativa total?\n2. ¿Qué segmento genera más utilidad operativa y cuál tiene el mayor margen?\n3. ¿Qué segmento crece más rápido?\n4. ¿Cómo cambia la mezcla de ingresos por producto/servicio y por geografía?\n\n## Abrir el dashboard\n\nAbre `resultados/dashboard.html` en un navegador moderno. El selector permite filtrar por ejercicio fiscal.\n\n![Vista previa del dashboard](resultados/imagenes/dashboard_preview.png)\n\n## Power BI\n\nEn Power BI Desktop importa `data/processed/microsoft_segment_results.csv`. Los archivos de ayuda están en `codigo/power_bi/`: adapta `PowerQuery_M.pq`, configura la ruta local del CSV, crea las relaciones descritas en `model_notes.md` y añade las medidas DAX.\n\n## Reproducir\n\n```powershell\npython codigo/scripts/build_project.py\nnode codigo/scripts/build_workbook.mjs\n```\n\nEl script de datos comprueba que los ingresos por segmento, producto/servicio y geografía concilien con los totales reportados en FY2023, FY2024 y FY2025.\n\n## Fuente\n\nMicrosoft, [Annual Report FY2025](https://www.microsoft.com/investor/reports/ar25/), Note 18 — Segment Information and Geographic Data. La tabla presenta resultados comparativos recastados para FY2023–FY2025. Consulta `documentacion/source_notes.md` para metodología y limitaciones.\n""", encoding="utf-8")

(ROOT / "codigo/power_bi/model_notes.md").write_text("""# Modelo Power BI\n\n## Tablas\n\n- **FactSegment**: importa `microsoft_segment_results.csv`, una fila por ejercicio y segmento.\n- **DimDate**: calendario diario desde 2023-07-01 hasta 2025-06-30.\n- **DimSegment**: lista distinta de segmentos de `FactSegment`.\n- **FactProductRevenue**: `microsoft_product_revenue.csv`; ingresos por producto/servicio y año. No tiene costo ni utilidad asociados.\n- **FactGeographyRevenue**: `microsoft_geography_revenue.csv`; ingresos por ubicación de clientes y año. No tiene costo ni utilidad asociados.\n\n## Calendario DAX\n\n```DAX\nDimDate =\nADDCOLUMNS(\n    CALENDAR(DATE(2023,7,1), DATE(2025,6,30)),\n    "Fiscal Year", YEAR(EDATE([Date], 6)),\n    "Fiscal Quarter", "Q" & ROUNDUP(MONTH(EDATE([Date], 6)) / 3, 0),\n    "Month", FORMAT([Date], "MMM")\n)\n```\n\nMarca `DimDate` como tabla de fechas usando `[Date]`. Crea relaciones 1:* desde `DimDate[Date]` a las fechas de cierre fiscal de cada tabla de hechos, y desde `DimSegment[Segment]` a `FactSegment[Segment]`. Como el hecho es anual, el registro de FY2025 lleva fecha 2025-06-30. No trates esos cierres como valores mensuales.\n\nPara un modelo más simple, usa `FiscalYear` como eje categórico en vez de DimDate.\n""", encoding="utf-8")

print(f"Generated {len(segment_rows)} segment rows, {len(product_rows)} product rows, {len(geography_rows)} geography rows; FY2025 revenue ${fy25[0]:,}m, operating income ${fy25[3]:,}m.")
