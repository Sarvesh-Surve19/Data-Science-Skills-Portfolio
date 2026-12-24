# Analysis findings from UCI Online Retail II

## Scope and cleaning

The UCI workbook contains 1,067,371 rows across two worksheets. The cleaning code renames the source fields `Price` and `Customer ID` to consistent internal names, parses invoice dates, and converts quantity, price, and customer ID to numeric values. Sales summaries retain non-cancellation invoices with positive quantity and unit price and a valid date. This leaves 1,041,670 transaction lines.

The retained line values total £20,972,594.57 across 40,077 invoices. This is a positive-line total. It does not represent net recognized revenue, because returns and discounts are not treated as an accounting ledger. Customer analyses omit rows without customer IDs. The source has 22.77% missing customer IDs, so customer metrics do not cover every sale.

## Sales patterns

The strongest monthly peaks occur in November 2010 and November 2011. December 2011 is only partial: the dataset ends on 9 December, so its monthly total is not comparable to complete months. The United Kingdom leads recorded country revenue, followed by EIRE, the Netherlands, Germany, and France. These rankings describe source records, not market share or profit.

Top product revenue rankings are available in the analysis script output. Product descriptions include operational entries such as postage and manual adjustments, so a future product-performance report should classify merchandise separately from service and adjustment lines before using the ranking for stock decisions.

## RFM segmentation

RFM fields use the last valid source timestamp plus one day as the recency reference. Frequency counts distinct invoice strings and monetary value sums positive line values per identified customer. The model applies `log1p` to the three RFM columns, standardizes them, and tests K-Means cluster counts from two to six. Silhouette scores use a fixed random sample capped at 10,000 customers. The run selected `k=2` with a sampled silhouette score of 0.438.

- Segment 0: 2,352 customers; median recency 24 days; median 8 invoices; median positive spend £2,871.48; summed spend £15.57m.
- Segment 1: 3,526 customers; median recency 295.5 days; median 2 invoices; median positive spend £418.09; summed spend £2.17m.

The clusters show a broad separation between recently active, higher-frequency customers and less-recent, lower-frequency customers. K-Means assigns arbitrary integer labels, and the silhouette value is a diagnostic rather than proof of commercially useful segments. Sensitivity checks, time-based validation, and campaign experiments are needed before operational use.

## Business recommendations to test

1. Test a retention offer for the less-recent customer group. Randomly hold out eligible customers and compare incremental repeat purchase and margin against a no-offer group.
2. Test service and replenishment benefits for the recently active group rather than immediately discounting them. Measure repeat revenue and contribution margin.
3. Rebuild product rankings after excluding postage, manual entries, and other non-merchandise descriptions. Use the resulting list to inform merchandising review, not automatic procurement.
4. Improve customer ID capture. The current missing-ID share limits repeat behavior analysis and attribution.
5. Compare month-to-month sales using full months only. The final December observation covers only the first nine days.

## Reproducibility

Run `python scripts/download_data.py`, then execute `python projects/ecommerce_sales_analysis/analyze.py` and `python projects/customer_segmentation/segment.py`. The generated JSON, CSV, and PNG outputs are stored under `outputs/`. The source dataset is not committed. UCI's dataset page and CC BY 4.0 licensing information are documented in the repository README.
