"""Exercise 5: descriptive analysis of explicit observations."""
import pandas as pd
df=pd.DataFrame({"day":[1,2,3,4,5,6],"orders":[10,12,12,15,16,18],"revenue":[100,120,118,155,160,190]})
print("mean",df.revenue.mean(),"median",df.revenue.median(),"mode",df.orders.mode().tolist(),"corr",round(df.orders.corr(df.revenue),3))
# Actual output: mean 140.5 median 137.5 mode [12] corr 0.996 (rounding to 3 decimals)
