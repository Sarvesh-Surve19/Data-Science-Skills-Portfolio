from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"scripts"))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, seaborn as sns
from common import ROOT, load_retail, prepare, valid_sales
import pandas as pd
raw=prepare(load_retail()); sales=valid_sales(raw); identified=sales.dropna(subset=["CustomerID"]).copy()
(ROOT/"outputs/reports").mkdir(parents=True,exist_ok=True); (ROOT/"outputs/charts").mkdir(parents=True,exist_ok=True)
sales["Month"]=sales["InvoiceDate"].dt.to_period("M").astype(str)
monthly=sales.groupby("Month",as_index=False).agg(revenue=("Revenue","sum"),invoices=("Invoice","nunique"))
country=sales.groupby("Country")["Revenue"].sum().sort_values(ascending=False).head(10)
product=sales.groupby("Description")["Revenue"].sum().sort_values(ascending=False).head(10)
customer=identified.groupby("CustomerID").agg(revenue=("Revenue","sum"),orders=("Invoice","nunique"),last_purchase=("InvoiceDate","max")).sort_values("revenue",ascending=False).head(10)
sns.set_theme(style="whitegrid"); fig,ax=plt.subplots(figsize=(12,5)); ax.plot(monthly.Month,monthly.revenue,marker="o");ax.tick_params(axis="x",rotation=70);ax.set(title="Monthly net sales value (positive, non-cancelled lines)",ylabel="Revenue (GBP)");fig.tight_layout();fig.savefig(ROOT/"outputs/charts/monthly_revenue.png",dpi=160);plt.close(fig)
fig,ax=plt.subplots(figsize=(10,6));country.sort_values().plot.barh(ax=ax);ax.set(title="Top 10 countries by recorded revenue",xlabel="Revenue (GBP)");fig.tight_layout();fig.savefig(ROOT/"outputs/charts/top_countries.png",dpi=160);plt.close(fig)
fig,ax=plt.subplots(figsize=(10,6));product.sort_values().plot.barh(ax=ax);ax.set(title="Top 10 products by recorded revenue",xlabel="Revenue (GBP)");fig.tight_layout();fig.savefig(ROOT/"outputs/charts/top_products.png",dpi=160);plt.close(fig)
monthly.to_csv(ROOT/"outputs/reports/monthly_revenue.csv",index=False); customer.to_csv(ROOT/"outputs/reports/top_customers.csv")
summary={'source_rows':len(raw),'sales_rows':len(sales),'identified_sales_rows':len(identified),'unique_customers':int(identified.CustomerID.nunique()),'unique_invoices':int(sales.Invoice.nunique()),'gross_positive_line_revenue_gbp':float(sales.Revenue.sum()),'date_min':str(sales.InvoiceDate.min()),'date_max':str(sales.InvoiceDate.max()),'missing_customer_share':float(raw.CustomerID.isna().mean())}
pd.Series(summary).to_json(ROOT/"outputs/reports/analysis_summary.json",indent=2)
print(pd.Series(summary).to_string());print("\nTop 5 countries:\n",country.head().to_string());print("\nTop 5 products:\n",product.head().to_string())
