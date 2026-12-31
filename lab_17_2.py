# Calculating block vibration
x = [-1, 1, -1, 1, -4, 4, -5, 5]
k = 1
from math import sqrt
y = []
for i in range(0,len(x),2):
    a,b = x[i:i+2]
    rms = k*sqrt((a*a+b*b)/2)
    y.extend([rms,rms])
for i,v in enumerate(y):
    print(i, round(float(v),4))
