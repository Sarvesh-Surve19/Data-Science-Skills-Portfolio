# Customer segmentation analysis

Run from the repository root after `python scripts/download_data.py`:

```bash
python projects/customer_segmentation/segment.py
```

The script computes recency, distinct-invoice frequency, and positive line monetary value for customers with IDs. It log-transforms and standardizes these features, evaluates K-Means models for k=2 through 6 with silhouette scores, and profiles the selected clustering. Random seeds are fixed for repeatability. Silhouette sampling is capped at 10,000 customers to control runtime.

Generated files include `outputs/reports/customer_segments.csv`, `segment_profiles.csv`, `k_selection.csv`, and `outputs/charts/customer_segments.png`. Cluster numbers are arbitrary. Treat recommendations as hypotheses for controlled testing, not customer policy. See [`../../docs/analysis_findings.md`](../../docs/analysis_findings.md).
