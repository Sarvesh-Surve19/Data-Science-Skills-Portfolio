"""Exercise 4: core statistical charts from a small explicit dataset."""
import pandas as pd, seaborn as sns, matplotlib.pyplot as plt
df=pd.DataFrame({"month":["Jan","Feb","Mar","Apr"],"sales":[120,145,132,180],"orders":[12,15,14,19],"basket":[10,9.7,9.4,9.5]})
sns.set_theme();fig,ax=plt.subplots(2,3,figsize=(13,7))
sns.barplot(data=df,x="month",y="sales",ax=ax[0,0]);sns.lineplot(data=df,x="month",y="sales",marker="o",ax=ax[0,1]);sns.histplot(df.sales,ax=ax[0,2]);sns.scatterplot(data=df,x="orders",y="sales",ax=ax[1,0]);sns.boxplot(data=df,y="basket",ax=ax[1,1]);sns.heatmap(df[["sales","orders","basket"]].corr(),annot=True,ax=ax[1,2]);fig.tight_layout();fig.savefig("visualization_exercise.png")
print("Saved six chart types to visualization_exercise.png")
