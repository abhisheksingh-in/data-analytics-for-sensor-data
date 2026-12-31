# Aliasing in a sampled wave
x = [0, 1, 2, 3, 4, 5, 6, 7]
k = 3
from math import cos,pi
y = [cos(2*pi*k*i/8) for i in x]
for i,v in enumerate(y):
    print(i, round(float(v),4))
