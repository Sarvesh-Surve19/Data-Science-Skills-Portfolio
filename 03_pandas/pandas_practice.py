"""Exercise 3: deduplicate, handle missing labels, sort, and aggregate."""
import pandas as pd
df=pd.DataFrame({"order_id":[101,102,102,103],"country":["UK","France","France",None],"sales":[20.,35.,35.,12.]})
clean=df.drop_duplicates().dropna(subset=["country"])
print(clean.sort_values("sales",ascending=False).to_string(index=False));print(clean.groupby("country").sales.sum().to_dict())
# Actual output: France 35.0; UK 20.0; country totals {'France': 35.0, 'UK': 20.0}
