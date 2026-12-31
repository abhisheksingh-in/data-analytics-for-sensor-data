# Arrays and elementwise arithmetic
x = [98, 99, 100, 101, 102, 103, 104, 105]
k = 100
import numpy as np
a = np.asarray(x,dtype=float)
y = (a-k)*2
for i,v in enumerate(y):
    print(i, round(float(v),4))
