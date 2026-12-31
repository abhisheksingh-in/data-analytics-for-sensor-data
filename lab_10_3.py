# Correlation under a common trend
x = [0, 1, 2, 3, 4, 5, 6, 7]
k = 0.5
import numpy as np
y = [k*t+(-1)**t for t in x]
r = np.corrcoef(x,y)[0,1]
for i,v in enumerate(y):
    print(i, round(float(v),4))
print("r", r)
