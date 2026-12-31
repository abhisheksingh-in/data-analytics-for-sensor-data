# Building a labelled Series
x = [18, 19, 20, 21, 22, 23, 24, 25]
k = 0
import pandas as pd
t = pd.date_range("2026-01-01",
    periods=len(x),freq="min",tz="UTC")
s = pd.Series(x,index=t,name="air")
y = (s+k).to_numpy()
for i,v in enumerate(y):
    print(i, round(float(v),4))
