from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"scripts"))
import streamlit as st, pandas as pd, matplotlib.pyplot as plt, seaborn as sns
from common import load_retail,prepare,valid_sales
st.set_page_config(page_title="Retail sales insights",layout="wide");st.title("Retail sales insights")
@st.cache_data
def get_data():return valid_sales(prepare(load_retail()))
df=get_data(); countries=sorted(df.Country.dropna().unique());selected=st.sidebar.multiselect("Countries",countries,default=countries[:5]);dmin,dmax=df.InvoiceDate.min().date(),df.InvoiceDate.max().date();dates=st.sidebar.date_input("Date range",(dmin,dmax),min_value=dmin,max_value=dmax)
if len(dates)==2: df=df[df.InvoiceDate.between(pd.Timestamp(dates[0]),pd.Timestamp(dates[1])+pd.Timedelta(days=1))]
if selected: df=df[df.Country.isin(selected)]
a,b,c=st.columns(3);a.metric("Revenue (GBP)",f"£{df.Revenue.sum():,.0f}");b.metric("Invoices",f"{df.Invoice.nunique():,}");c.metric("Customers",f"{df.CustomerID.nunique():,}")
df["Month"]=df.InvoiceDate.dt.to_period("M").astype(str);monthly=df.groupby("Month").Revenue.sum();st.subheader("Monthly revenue");st.line_chart(monthly)
st.subheader("Country performance");st.bar_chart(df.groupby("Country").Revenue.sum().sort_values(ascending=False).head(15));st.subheader("Top products");st.dataframe(df.groupby("Description").Revenue.sum().sort_values(ascending=False).head(20))
