# Saving a reproducible extract
x = [1.2345, 1.2389, 1.24, 1.245, 1.251,
     1.259, 1.261, 1.27]
k = 2
from io import StringIO
buf = StringIO()
for v in x:
    print(f"{v:.{k}f}",file=buf)
buf.seek(0)
y = [float(s) for s in buf]
for i,v in enumerate(y):
    print(i, round(float(v),5))
