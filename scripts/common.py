from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "raw"
def load_retail():
    files = list(DATA.glob("*.xlsx"))
    if files:
        book = pd.ExcelFile(files[0])
        return pd.concat([pd.read_excel(files[0], sheet_name=s) for s in book.sheet_names], ignore_index=True)
    files = list(DATA.glob("*.csv"))
    if files: return pd.read_csv(files[0], encoding_errors="replace")
    raise FileNotFoundError("Dataset missing. Run: python scripts/download_data.py")
def prepare(df):
    df=df.copy(); df.columns=[str(c).strip() for c in df.columns]
    df=df.rename(columns={"Price":"UnitPrice","Customer ID":"CustomerID","InvoiceNo":"Invoice"})
    df["InvoiceDate"]=pd.to_datetime(df["InvoiceDate"], errors="coerce", dayfirst=True)
    for c in ["Quantity","UnitPrice","CustomerID"]: df[c]=pd.to_numeric(df[c],errors="coerce")
    df["Revenue"]=df["Quantity"]*df["UnitPrice"]
    return df
def valid_sales(df):
    return df.loc[~df["Invoice"].astype(str).str.upper().str.startswith("C") & (df["Quantity"]>0) & (df["UnitPrice"]>0) & df["InvoiceDate"].notna()].copy()
