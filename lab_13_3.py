# Tail latency and deadlines
x = [3, 4, 4, 5, 6, 7, 9, 42]
k = 8
from math import ceil
rank = ceil(0.95*len(x))
p95 = sorted(x)[rank-1]
y = [max(0,v-k) for v in x]
for i,v in enumerate(y):
    print(i, round(float(v),4))
print("p95", p95)
