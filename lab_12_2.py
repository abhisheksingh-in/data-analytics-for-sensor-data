# Maintaining a rolling sum
x = [3, 2, 7, 1, 4, 8, 2, 5]
k = 3
from collections import deque
q = deque()
s = 0
y = []
for v in x:
    q.append(v)
    s += v
    if len(q)>k:
        s -= q.popleft()
    y.append(s)
for i,v in enumerate(y):
    print(i, round(float(v),4))
