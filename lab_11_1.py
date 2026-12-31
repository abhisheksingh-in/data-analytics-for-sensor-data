# A message that carries its meaning
x = [18, 18.2, 18.4, 19, 20, 21, 22, 23]
k = 100
import json
y = []
for i,v in enumerate(x):
    d = dict(id=k,t=i,temp_C=v)
    s = json.dumps(d,separators=(",",":"))
    y.append(len(s.encode("utf-8")))
for i,v in enumerate(y):
    print(i, round(float(v),4))
