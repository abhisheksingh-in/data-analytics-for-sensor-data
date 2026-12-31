# Grouping by instrument
x = [10, 20, 12, 19, 14, 18, 16, 17]
k = 18
import pandas as pd
d = pd.DataFrame({"v":x,
    "id":list("ABABABAB")})
m = d.groupby("id").v.transform("mean")
m = m.where(d.id=="A",k)
y = (d.v-m).to_numpy()
for i,v in enumerate(y):
    print(i, round(float(v),4))
