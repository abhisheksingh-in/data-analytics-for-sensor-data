# Boolean masks and substitution
x = [44, 46, -5, 47, 105, 50, 49, 48]
k = 46
import numpy as np
a = np.array(x)
ok = (a>=0) & (a<=100)
y = np.where(ok,a,k)
for i,v in enumerate(y):
    print(i, round(float(v),4))
