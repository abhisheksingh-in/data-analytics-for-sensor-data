# Energy versus signed average
x = [1, -1, 2, -2, 3, -3, 4, -4]
k = 1
import numpy as np
a = np.asarray(x,float)*k
n = np.arange(1,len(a)+1)
y = np.sqrt(np.cumsum(a*a)/n)
for i,v in enumerate(y):
    print(i, round(float(v),4))
