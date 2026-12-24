"""Exercise 2: vectorized array arithmetic."""
import numpy as np
q=np.array([2,1,5,3]); p=np.array([4.5,10,1.2,3.25]); x=q*p
print(x, x.sum(), round(x.mean(),2), round(np.median(x),2))
# Actual output: [ 9.   10.    6.    9.75] 34.75 8.69 9.38
