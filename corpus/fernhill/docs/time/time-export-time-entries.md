---
id: time-export-time-entries
title: Export time entries to CSV, XLSX or PDF
category: time
---
# Export time entries to CSV, XLSX or PDF

You can export time entries for payroll, client reporting or your own analysis. Exports always contain the entries that match the report's current filters, so set the date range, members and projects first. This article covers exporting individual entries; exporting whole timesheets is covered separately.

## Export from a report

1. Open **Reports > Detailed** (or Summary for grouped totals).
2. Set the filters and date range.
3. Click **Export** in the top right corner and pick **CSV**, **XLSX** or **PDF**.

Small exports download straight away. When an export has more than 10,000 rows, Fernhill prepares it in the background and emails you a download link that stays valid for 7 days.

## Format limits

| Format | Maximum rows | Best for |
|---|---|---|
| CSV | 100,000 | Importing into payroll or other tools |
| XLSX | 100,000 | Spreadsheets with formatted columns |
| PDF | 5,000 | Sharing a readable report with a client |

If an export is over the limit, Fernhill shows "Too many entries for this format. Narrow the date range or choose CSV."

## Columns and formats

The export includes the columns currently shown in the report. Durations are written in the format chosen in **Profile > Preferences > Duration format**: decimal hours (1.50) or hours and minutes (1:30). Dates use ISO format (2026-03-14) in CSV and XLSX and your locale format in PDF.

CSV files are UTF-8 with a comma delimiter. If your spreadsheet program expects semicolons, choose **CSV (semicolon)** in the export menu.

## Rounding and amounts

If workspace rounding is on and the report's **Rounding** switch is enabled, exported durations and amounts are rounded. Billable amounts and rate columns are included only when the person exporting is allowed to see rates, and Cost and Profit columns only when they are allowed to see cost.

## Exporting with the API

For regular exports into another system, use the API instead of downloading files. Call `GET https://api.fernhill.example/v2/time_entries` with `start_date` and `end_date` parameters. Results are paginated at 200 entries per page.

## Troubleshooting exports

- **Exported file is missing people.** Members who are not allowed to see all tracked time only export their own entries.
- **Accented characters look wrong in the spreadsheet.** Open the CSV with the import wizard and pick UTF-8, or use XLSX.
- **Download link expired.** Links last 7 days; start the export again.
