# Recognising duplicate deliveries
x = [1, 2, 2, 3, 1, 4, 3, 5]
k = 3
from collections import deque
seen = deque(maxlen=k)
y = []
for v in x:
    fresh = v not in seen
    y.append(int(fresh))
    if fresh:
        seen.append(v)
for i,v in enumerate(y):
    print(i, round(float(v),4))
