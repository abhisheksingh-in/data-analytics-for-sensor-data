# Repeatability of an average
x = [2, 3, 4, 5, 6, 8, 10, 16]
k = 0.3
from math import sqrt
y = [k/sqrt(n) for n in x]
for i,v in enumerate(y):
    print(i, round(float(v),4))
