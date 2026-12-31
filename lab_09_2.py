# Median filtering at edges
x = [4, 4, 30, 4, 9, 9, 9, 9]
k = 2
from statistics import median
y = []
for i in range(len(x)):
    a = max(0,i-k)
    y.append(median(x[a:i+k+1]))
for i,v in enumerate(y):
    print(i, round(float(v),4))
