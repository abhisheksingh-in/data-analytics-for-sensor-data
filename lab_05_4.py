# Resampling onto fixed bins
x = [2, 4, 6, 8, 10, 12, 14, 16]
k = 3
import pandas as pd
t = pd.date_range("2026-01-01",
    periods=len(x),freq="min")
s = pd.Series(x,index=t)
b = s.resample(f"{k}min").mean()
y = b.reindex(t,method="ffill").values
for i,v in enumerate(y):
    print(i, round(float(v),4))
