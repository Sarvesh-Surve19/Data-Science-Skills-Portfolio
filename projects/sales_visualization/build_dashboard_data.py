from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"scripts"))
from common import ROOT,load_retail,prepare,valid_sales
df=valid_sales(prepare(load_retail()));df["Month"]=df.InvoiceDate.dt.to_period("M").astype(str)
out=ROOT/"outputs/reports";out.mkdir(parents=True,exist_ok=True)
summary=df.groupby(["Month","Country"],as_index=False).agg(revenue_gbp=("Revenue","sum"),invoices=("Invoice","nunique"),customers=("CustomerID","nunique"))
summary.to_csv(out/"dashboard_month_country.csv",index=False);print(f"Wrote {len(summary):,} monthly-country aggregates from {len(df):,} valid transaction lines")
