# Data Science Skills Portfolio

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) [![Dataset: UCI](https://img.shields.io/badge/Data-UCI%20Online%20Retail%20II-2E8B57)](https://archive.ics.uci.edu/dataset/502/online+retail+ii)

A practical, reproducible path through Python, data wrangling, visualization, exploratory analysis, Git, and three portfolio analyses. The projects use the real UCI Online Retail II dataset; raw data is downloaded on demand and is not committed. Analytical outputs are generated from source data by the included scripts.

## Objectives

1. Learn industry-standard Python data-science tools and workflows.
2. Demonstrate core skills through executable exercises and tested notebooks.
3. Publish clear portfolio projects with reproducible analysis and business recommendations.

## Stack and skills

Python 3, JupyterLab/Google Colab, Pandas, NumPy, Matplotlib, Seaborn, scikit-learn, Git, GitHub, and VS Code. Work includes data loading, validation, cleaning, feature creation, summary statistics, visualization, customer RFM segmentation, K-Means, model selection, documentation, and version control.

## Practical exercises

| Folder | Focus |
|---|---|
| `01_python_fundamentals/` | Types, control flow, functions, collections, files, exceptions |
| `02_numpy/` | Array creation, indexing, arithmetic, statistics |
| `03_pandas/` | CSV/Excel, filtering, aggregation, missing values, duplicates |
| `04_data_visualization/` | Bar, line, histogram, scatter, box, correlation plots |
| `05_exploratory_data_analysis/` | Descriptive statistics and pattern interpretation |
| `06_git_github/` | Branching, commits, publishing, README practice |

Every coding exercise includes a problem, objective, executable code, actual output, explanation, and learning outcome.

## Portfolio projects

- **E-commerce sales analysis:** cleaned transaction analysis, sales trends, country and product rankings, customer metrics, and computed insights.
- **Customer segmentation:** recency-frequency-monetary features, scaled K-Means, silhouette-based model selection, segment profiles, and recommendations.
- **Sales visualization:** a generated visual collection and an interactive Streamlit dashboard option with country and date filters.

## Quick start

```bash
git clone https://github.com/Sarvesh-Surve19/Data-Science-Skills-Portfolio.git
cd Data-Science-Skills-Portfolio
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scripts/download_data.py
python projects/ecommerce_sales_analysis/analyze.py
python projects/customer_segmentation/segment.py
python projects/sales_visualization/build_dashboard_data.py
jupyter lab
```

In Google Colab, open a notebook from this repository. Run the setup cell and follow its UCI dataset download instructions. To run an individual notebook locally: `jupyter nbconvert --execute --to notebook --inplace path/to/notebook.ipynb`. Dataset-dependent notebooks expect the downloaded workbook under `data/raw/`.

## Data source and integrity

Chen, D. (2019). *Online Retail II* [Dataset]. UCI Machine Learning Repository. [https://doi.org/10.24432/C5CG6D](https://doi.org/10.24432/C5CG6D). Licensed CC BY 4.0. The source describes about 1.07 million transaction rows spanning 1 Dec 2009 to 9 Dec 2011. The data includes cancellations and missing customer IDs. Scripts exclude cancellations and invalid quantity/price from sales metrics; they keep the raw source unchanged. No values or conclusions are hard-coded as if they were analytical results.

## Computed findings

The results below were computed from both workbook sheets after excluding cancellation invoices, non-positive quantities and prices, and invalid dates. Revenue is the sum of retained positive line values, not net accounting revenue. Customer metrics omit rows without a customer ID.

- The source contains 1,067,371 rows. The defined sales filter retains 1,041,670 lines.
- Retained lines total £20,972,594.57 across 40,077 unique invoices.
- The 805,549 retained lines with customer IDs represent 5,878 distinct customers.
- Customer ID is absent from 22.77% of the original rows.
- The leading countries after the United Kingdom are EIRE, the Netherlands, Germany, and France.
- The selected two-cluster K-Means solution has a sampled silhouette score of 0.438. One cluster has more recent and frequent customers with higher median spend. Cluster labels are arbitrary; this is exploratory, not a validated targeting policy.

See [`outputs/reports/analysis_summary.json`](outputs/reports/analysis_summary.json), [`outputs/reports/segment_profiles.csv`](outputs/reports/segment_profiles.csv), and [`docs/analysis_findings.md`](docs/analysis_findings.md) for exact values and interpretation.

## Repository layout

```text
01_python_fundamentals/       02_numpy/                    03_pandas/
04_data_visualization/        05_exploratory_data_analysis/ 06_git_github/
projects/ecommerce_sales_analysis/  projects/customer_segmentation/
projects/sales_visualization/ scripts/ docs/ outputs/charts/ outputs/reports/
```

## Visual outputs

### Monthly sales

![Monthly positive line sales in GBP](outputs/charts/monthly_revenue.png)

### Country comparison

![Top countries by recorded positive line sales](outputs/charts/top_countries.png)

### Customer clusters

![RFM customer clusters](outputs/charts/customer_segments.png)

Charts are generated from the source workbook. Rebuild them with the project scripts.

## Learning outcomes

See [`docs/learning_outcomes.md`](docs/learning_outcomes.md) and [`docs/tools_documentation.md`](docs/tools_documentation.md). All notebooks are designed to run independently with Python 3 and the listed dependencies.

## Improvements to explore

Add unit tests and CI, benchmark alternative clustering methods, expand the dashboard with cohort retention, and add a cloud deployment workflow.

## Resume description

**Data Science Portfolio — Python, Pandas, NumPy, scikit-learn:** Built reproducible workflows for retail transaction analysis, data visualization, and RFM customer segmentation; automated data cleaning and chart generation; documented findings and business recommendations using a licensed UCI dataset. Replace this wording with measured, verified results relevant to your own contribution.

## GitHub topics

`data-science` `python` `pandas` `numpy` `scikit-learn` `jupyter-notebook` `exploratory-data-analysis` `customer-segmentation` `data-visualization` `portfolio-project`

## Publish updates

```bash
git add .
git commit -m "Build reproducible data science skills portfolio"
git push origin main
```
