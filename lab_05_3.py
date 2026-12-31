# Limiting forward fills
x = [2, -1, -1, -1, 6, -1, 7, 8]
k = 3
import pandas as pd
s = pd.Series(x,dtype=float)
s = s.mask(s==-1)
filled = s.ffill(limit=k)
y = filled.fillna(-1).to_numpy()
for i,v in enumerate(y):
    print(i, round(float(v),4))
