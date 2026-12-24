# E-commerce sales data analysis

Uses the UCI Online Retail II workbook (CC BY 4.0; DOI: [10.24432/C5CG6D](https://doi.org/10.24432/C5CG6D)). Run from the repository root after `python scripts/download_data.py`:

```bash
python projects/ecommerce_sales_analysis/analyze.py
```

The analysis combines both workbook sheets, normalizes source columns, parses dates, and calculates line value as quantity × unit price. It excludes cancellation invoices, non-positive quantity/price, and invalid dates from sales summaries. Rows with missing customer IDs remain in sales totals but are excluded from customer-level metrics. Revenue is a positive line-value sum, not accounting net revenue.

Generated outputs include `analysis_summary.json`, `monthly_revenue.csv`, `top_customers.csv`, and charts for monthly revenue, top countries, and top products under `outputs/`. See [`../../docs/analysis_findings.md`](../../docs/analysis_findings.md) for computed findings and interpretation.
