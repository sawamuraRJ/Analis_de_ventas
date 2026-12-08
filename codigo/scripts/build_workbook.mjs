import fs from 'node:fs/promises';
import { createRequire } from 'node:module';
const runtimeRequire = createRequire('C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1207-868-0_26.1207.868.0_x64__3k8sg7r9htsxt/dependencies/node/.runtime_anchor.cjs');
const { SpreadsheetFile, Workbook } = await import(`file:///${runtimeRequire.resolve('@oai/artifact-tool').replaceAll('\\', '/')}`);

const root = new URL('../../', import.meta.url).pathname.replace(/^\//, '').replaceAll('%20', ' ');
const readJson = async (p) => JSON.parse(await fs.readFile(new URL(p, import.meta.url), 'utf8'));
const payload = await readJson('./dashboard_data.json');
const workbook = Workbook.create();
const dashboard = workbook.worksheets.add('Dashboard');
const segmentSheet = workbook.worksheets.add('Segment Data');
const productSheet = workbook.worksheets.add('Product Revenue');
const geoSheet = workbook.worksheets.add('Geography');
const checksSheet = workbook.worksheets.add('Annual Totals');
const auditSheet = workbook.worksheets.add('Checks');
const navy = '#233B50';
const blue = '#336B87';
const pale = '#EAF1F5';
const ink = '#172033';
const font = 'Helvetica Neue';

for (const sheet of [dashboard, segmentSheet, productSheet, geoSheet, checksSheet, auditSheet]) {
  sheet.showGridLines = false;
  sheet.getRange('A1:O60').format.font = { name: font, size: 10, color: ink };
  sheet.getRange('A1:A60').format.columnWidth = 2.8;
  sheet.getRange('B1:B60').format.columnWidth = 37;
  sheet.freezePanes.freezeRows(5);
}

function title(sheet, name, lastCol) {
  sheet.getRange(`B2:${lastCol}2`).format.borders = { bottom: { style: 'thin', color: blue } };
  sheet.getRange('B2').values = [[name]];
  sheet.getRange('B2').format.font = { name: font, size: 15, bold: true, color: navy };
  sheet.getRange('B3').values = [[sheet.name]];
  sheet.getRange('B3').format.font = { name: font, size: 9, italic: true, color: '#64748B' };
}
function header(range) {
  range.format = { fill: navy, font: { name: font, size: 10, bold: true, color: '#FFFFFF' },
    horizontalAlignment: 'center', verticalAlignment: 'center', wrapText: true };
  range.format.rowHeight = 28;
}
function tableSheet(sheet, name, headers, rows, tableName) {
  title(sheet, name, String.fromCharCode(65 + headers.length));
  sheet.getRangeByIndexes(4, 1, 1, headers.length).values = [headers];
  if (rows.length) sheet.getRangeByIndexes(5, 1, rows.length, headers.length).values = rows;
  const lastCol = String.fromCharCode(65 + headers.length);
  const lastRow = 5 + rows.length;
  header(sheet.getRange(`B5:${lastCol}5`));
  sheet.getRange(`B5:${lastCol}${lastRow}`).format.verticalAlignment = 'center';
  sheet.getRange(`B5:${lastCol}${lastRow}`).format.rowHeight = 16;
  sheet.tables.add(`B5:${lastCol}${lastRow}`, true, tableName);
  sheet.getRange(`B5:${lastCol}${lastRow}`).format.autofitColumns();
  sheet.getRange('A1:A100').format.columnWidth = 2.8;
  sheet.freezePanes.freezeRows(5);
}

// Segment source and derived profitability metrics.
title(segmentSheet, 'Microsoft Segment Results FY2023–FY2025', 'J');
const segHeaders = ['FiscalYear', 'FiscalYearEnd', 'Segment', 'Revenue_USD_Millions', 'CostOfRevenue_USD_Millions', 'OperatingExpenses_USD_Millions', 'OperatingIncome_USD_Millions', 'GrossProfit_USD_Millions', 'OperatingMargin'];
segmentSheet.getRange('B5:J5').values = [segHeaders];
const segValues = payload.segments.map(x => [x.FiscalYear, new Date(`${x.FiscalYearEnd}T00:00:00Z`), x.Segment, x.Revenue_USD_Millions, x.CostOfRevenue_USD_Millions, x.OperatingExpenses_USD_Millions, x.OperatingIncome_USD_Millions, null, null]);
segmentSheet.getRange(`B6:J${5 + segValues.length}`).values = segValues;
for (let r = 6; r < 6 + segValues.length; r++) {
  segmentSheet.getRange(`I${r}:J${r}`).formulas = [[`=E${r}-F${r}`, `=IFERROR(H${r}/E${r},"")`]];
}
header(segmentSheet.getRange('B5:J5'));
segmentSheet.getRange(`B5:J${5 + segValues.length}`).format.rowHeight = 16;
segmentSheet.getRange(`C6:C${5 + segValues.length}`).format.numberFormat = 'yyyy-mm-dd';
segmentSheet.getRange(`E6:I${5 + segValues.length}`).format.numberFormat = '#,##0';
segmentSheet.getRange(`J6:J${5 + segValues.length}`).format.numberFormat = '0.0%';
segmentSheet.tables.add(`B5:J${5 + segValues.length}`, true, 'FactSegment');
segmentSheet.getRange('B1:B14').format.columnWidth = 12;
segmentSheet.getRange('C1:C14').format.columnWidth = 14;
segmentSheet.getRange('D1:D14').format.columnWidth = 37;
segmentSheet.getRange('E1:J14').format.columnWidth = 22;

const productRows = payload.products.map(x => [x.FiscalYear, x.ProductService, x.Revenue_USD_Millions]);
tableSheet(productSheet, 'Revenue by Product and Service', ['FiscalYear', 'ProductService', 'Revenue_USD_Millions'], productRows, 'FactProductRevenue');
productSheet.getRange(`D6:D${5 + productRows.length}`).format.numberFormat = '#,##0';
productSheet.getRange('C1:C40').format.columnWidth = 65;
productSheet.getRange('D1:D40').format.columnWidth = 24;

const geoRows = payload.geography.map(x => [x.FiscalYear, x.Geography, x.Revenue_USD_Millions]);
tableSheet(geoSheet, 'Revenue by Customer Geography', ['FiscalYear', 'Geography', 'Revenue_USD_Millions'], geoRows, 'FactGeographyRevenue');
geoSheet.getRange(`D6:D${5 + geoRows.length}`).format.numberFormat = '#,##0';
geoSheet.getRange('C1:C12').format.columnWidth = 28;
geoSheet.getRange('D1:D12').format.columnWidth = 24;

const totalRows = payload.annual.map(x => [x.FiscalYear, x.Revenue_USD_Millions, x.CostOfRevenue_USD_Millions, x.OperatingExpenses_USD_Millions, x.OperatingIncome_USD_Millions]);
tableSheet(checksSheet, 'Reported Company Totals and Reconciliation', ['FiscalYear', 'Revenue_USD_Millions', 'CostOfRevenue_USD_Millions', 'OperatingExpenses_USD_Millions', 'OperatingIncome_USD_Millions'], totalRows, 'FactAnnualTotal');
const base = 5 + totalRows.length;
title(auditSheet, 'Checks and Reconciliation', 'D');
auditSheet.getRange(`B5:D5`).values = [['FiscalYear', 'Segment Revenue Difference', 'Segment Operating Income Difference']];
header(auditSheet.getRange('B5:D5'));
auditSheet.getRange('B6:B8').values = [[2023], [2024], [2025]];
for (let r = 6; r <= 8; r++) {
  auditSheet.getRange(`C${r}:D${r}`).formulas = [[
    `=SUMIFS('Segment Data'!$E$6:$E$14,'Segment Data'!$B$6:$B$14,B${r})-SUMIFS('Annual Totals'!$C$6:$C$8,'Annual Totals'!$B$6:$B$8,B${r})`,
    `=SUMIFS('Segment Data'!$H$6:$H$14,'Segment Data'!$B$6:$B$14,B${r})-SUMIFS('Annual Totals'!$F$6:$F$8,'Annual Totals'!$B$6:$B$8,B${r})`,
  ]];
}
auditSheet.getRange('C6:D8').format.numberFormat = '#,##0;[Red](#,##0);-';
auditSheet.getRange('B11').values = [['Expected difference: 0. Amounts in USD millions.']];
auditSheet.getRange('B11').format.font = { italic: true, color: '#64748B' };

// Executive dashboard.
title(dashboard, 'Microsoft Sales and Profitability', 'N');
dashboard.getRange('B5:C5').values = [['Fiscal year', 2025]];
dashboard.getRange('B5').format.font = { bold: true, color: navy };
dashboard.getRange('C5').format = { fill: '#FFF2CC', horizontalAlignment: 'center', verticalAlignment: 'center', borders: { preset: 'outside', style: 'thin' } };
dashboard.getRange('C5').dataValidation = { rule: { type: 'list', values: ['2023', '2024', '2025'] } };
const cardPositions = [
  ['B7:D7', 'B8:D9', 'Revenue (USD millions)', `=SUMIFS('Annual Totals'!$C$6:$C$8,'Annual Totals'!$B$6:$B$8,$C$5)`],
  ['E7:G7', 'E8:G9', 'Operating income (USD millions)', `=SUMIFS('Annual Totals'!$F$6:$F$8,'Annual Totals'!$B$6:$B$8,$C$5)`],
  ['H7:J7', 'H8:J9', 'Operating margin', `=IFERROR(E8/B8,"")`],
  ['K7:N7', 'K8:N9', 'Revenue growth vs prior FY', `=IFERROR(B8/SUMIFS('Annual Totals'!$C$6:$C$8,'Annual Totals'!$B$6:$B$8,$C$5-1)-1,"")`],
];
for (const [labelRange, valueRange, label, formula] of cardPositions) {
  dashboard.getRange(labelRange.split(':')[0]).values = [[label]];
  dashboard.getRange(labelRange).format = { fill: pale, font: { bold: true, color: navy }, horizontalAlignment: 'center' };
  dashboard.getRange(valueRange.split(':')[0]).formulas = [[formula]];
  dashboard.getRange(valueRange).format = { fill: '#F7FAFC', font: { size: 17, bold: true, color: blue }, horizontalAlignment: 'center', verticalAlignment: 'center', borders: { preset: 'outside', style: 'thin', color: '#CBD5E1' } };
}
dashboard.getRange('B8').format.numberFormat = '$#,##0';
dashboard.getRange('E8').format.numberFormat = '$#,##0';
dashboard.getRange('H8').format.numberFormat = '0.0%';
dashboard.getRange('K8').format.numberFormat = '0.0%';

dashboard.getRange('B12:E12').values = [['Segment', 'Revenue (USD M)', 'Operating income (USD M)', 'Operating margin']];
dashboard.getRange('B13:B15').values = [[payload.segments[0].Segment], [payload.segments[1].Segment], [payload.segments[2].Segment]];
for (let r = 13; r <= 15; r++) {
  dashboard.getRange(`C${r}:E${r}`).formulas = [[
    `=SUMIFS('Segment Data'!$E$6:$E$14,'Segment Data'!$B$6:$B$14,$C$5,'Segment Data'!$D$6:$D$14,B${r})`,
    `=SUMIFS('Segment Data'!$H$6:$H$14,'Segment Data'!$B$6:$B$14,$C$5,'Segment Data'!$D$6:$D$14,B${r})`,
    `=IFERROR(D${r}/C${r},"")`,
  ]];
}
header(dashboard.getRange('B12:E12'));
dashboard.getRange('C13:D15').format.numberFormat = '$#,##0';
dashboard.getRange('E13:E15').format.numberFormat = '0.0%';
dashboard.getRange('B13:B15').format.wrapText = true;
dashboard.getRange('B13:E15').format.rowHeight = 32;

dashboard.getRange('B20:D20').values = [['FiscalYear', 'Revenue (USD M)', 'Operating income (USD M)']];
dashboard.getRange('B21:B23').values = [[2023], [2024], [2025]];
for (let r = 21; r <= 23; r++) dashboard.getRange(`C${r}:D${r}`).formulas = [[
  `=SUMIFS('Annual Totals'!$C$6:$C$8,'Annual Totals'!$B$6:$B$8,B${r})`,
  `=SUMIFS('Annual Totals'!$F$6:$F$8,'Annual Totals'!$B$6:$B$8,B${r})`,
]];
header(dashboard.getRange('B20:D20'));
dashboard.getRange('C21:D23').format.numberFormat = '$#,##0';

dashboard.getRange('B27:C27').values = [['Product or service', 'Revenue (USD M)']];
const productNames = [...new Set(payload.products.map(x => x.ProductService))];
dashboard.getRange(`B28:B${27 + productNames.length}`).values = productNames.map(x => [x]);
for (let r=28; r<28+productNames.length; r++) dashboard.getRange(`C${r}`).formulas = [[`=SUMIFS('Product Revenue'!$D$6:$D$35,'Product Revenue'!$B$6:$B$35,$C$5,'Product Revenue'!$C$6:$C$35,B${r})`]];
header(dashboard.getRange('B27:C27'));
dashboard.getRange(`C28:C${27 + productNames.length}`).format.numberFormat = '$#,##0';

const segmentChart = dashboard.charts.add('bar', [dashboard.getRange('B12:B15'), dashboard.getRange('C12:D15')]);
segmentChart.title = 'Segment revenue and operating income';
segmentChart.legend = { position: 'top', textStyle: { typeface: font, fontSize: 10 } };
segmentChart.setPosition('G12', 'N25');
const trendChart = dashboard.charts.add('line', dashboard.getRange('B20:D23'));
trendChart.title = 'Annual revenue and operating income';
trendChart.legend = { position: 'top', textStyle: { typeface: font, fontSize: 10 } };
trendChart.setPosition('G27', 'N40');
const productChart = dashboard.charts.add('bar', dashboard.getRange(`B27:C${27 + productNames.length}`));
productChart.title = 'Revenue by product and service for selected fiscal year';
productChart.hasLegend = false;
productChart.setPosition('G42', 'N57');
dashboard.getRange('B42').values = [['Source: Microsoft FY2025 Annual Report, Note 18. FY2023–FY2024 segment figures were recast by Microsoft. USD millions.']];
dashboard.getRange('B42').format.font = { size: 9, italic: true, color: '#64748B' };
dashboard.getRange('B1:B60').format.columnWidth = 38;
dashboard.getRange('C1:C60').format.columnWidth = 18;
dashboard.getRange('D1:D60').format.columnWidth = 24;
dashboard.getRange('E1:E60').format.columnWidth = 20;
dashboard.getRange('F1:F60').format.columnWidth = 3;
dashboard.freezePanes.unfreeze();

workbook.recalculate();
const info = await workbook.inspect({ kind: 'workbook,sheet,table,region,formula', sheetId: 'Dashboard', range: 'B5:E15', maxChars: 5000, tableMaxRows: 8, tableMaxCols: 8 });
console.log(info.ndjson);
const auditInfo = await workbook.inspect({ kind: 'region,formula', sheetId: 'Checks', range: 'B5:D8', maxChars: 2000, tableMaxRows: 6, tableMaxCols: 4 });
console.log(auditInfo.ndjson);
const preview = await workbook.render({ sheetName: 'Dashboard', range: 'B2:N57', scale: 1, format: 'png' });
await fs.writeFile(new URL('../../resultados/imagenes/dashboard_preview.png', import.meta.url), new Uint8Array(await preview.arrayBuffer()));
const out = await SpreadsheetFile.exportXlsx(workbook);
await out.save(new URL('../../resultados/Excel/Sales_Profitability_Analytics.xlsx', import.meta.url).pathname.replace(/^\//, '').replaceAll('%20', ' '));
console.log('Workbook exported.');
