# Matching a slower reference
x = [20, 21, 22, 23, 24, 25, 26, 27]
k = 2
import pandas as pd
a = pd.DataFrame(dict(t=range(8),v=x))
b = pd.DataFrame(dict(t=[0,4],r=[20,24]))
d = pd.merge_asof(a,b,on="t",
    direction="backward",tolerance=k)
y = (d.v-d.r).fillna(-9).values
for i,v in enumerate(y):
    print(i, round(float(v),4))
