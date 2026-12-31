# Accumulating evidence over a trip
x = [0, 0, 0, 10, 15, 10, 0, 0]
k = 10
from itertools import accumulate
y = list(accumulate(x,initial=k))[1:]
for i,v in enumerate(y):
    print(i, round(float(v),4))
