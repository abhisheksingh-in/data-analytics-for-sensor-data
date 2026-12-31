# Combining correlated components
x = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8]
k = 0
from math import sqrt
b = 0.4
y = [sqrt(max(0,a*a+b*b+2*k*a*b))
     for a in x]
for i,v in enumerate(y):
    print(i, round(float(v),4))
