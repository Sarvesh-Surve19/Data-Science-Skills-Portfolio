from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"scripts"))
from common import ROOT,load_retail,prepare,valid_sales
import pandas as pd, numpy as np, matplotlib;matplotlib.use("Agg")
import matplotlib.pyplot as plt,seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
df=valid_sales(prepare(load_retail())).dropna(subset=["CustomerID"]).copy()
anchor=df.InvoiceDate.max()+pd.Timedelta(days=1)
rfm=df.groupby("CustomerID").agg(Recency=("InvoiceDate",lambda x:(anchor-x.max()).days),Frequency=("Invoice","nunique"),Monetary=("Revenue","sum"))
rfm=rfm[(rfm.Monetary>0)&(rfm.Frequency>0)].copy(); X=np.log1p(rfm[["Recency","Frequency","Monetary"]])
scaled=StandardScaler().fit_transform(X); scores=[]; models={}
for k in range(2,min(7,len(rfm)-1)):
 model=KMeans(n_clusters=k,random_state=42,n_init=10); labels=model.fit_predict(scaled); score=silhouette_score(scaled,labels,sample_size=min(10000,len(labels)),random_state=42);scores.append((k,score));models[k]=(model,labels)
if not scores: raise ValueError("Too few customers for clustering")
best=max(scores,key=lambda x:x[1])[0]; rfm["Segment"]=models[best][1]
prof=rfm.groupby("Segment").agg(customers=("Recency","size"),median_recency_days=("Recency","median"),median_orders=("Frequency","median"),median_revenue_gbp=("Monetary","median"),total_revenue_gbp=("Monetary","sum")).sort_values("total_revenue_gbp",ascending=False)
out=ROOT/"outputs/reports";out.mkdir(parents=True,exist_ok=True);prof.to_csv(out/"segment_profiles.csv");pd.DataFrame(scores,columns=["k","silhouette"]).to_csv(out/"k_selection.csv",index=False);rfm.to_csv(out/"customer_segments.csv")
sns.set_theme(style="whitegrid");fig,ax=plt.subplots(figsize=(9,6));sns.scatterplot(data=rfm,x="Frequency",y="Monetary",hue="Segment",palette="tab10",alpha=.65,ax=ax);ax.set(xscale="log",yscale="log",title=f"Customer RFM clusters (K-Means, k={best})");fig.tight_layout();fig.savefig(ROOT/"outputs/charts/customer_segments.png",dpi=160);plt.close(fig)
print("Selected k:",best,"silhouette:",dict(scores)[best]);print(prof.to_string())
