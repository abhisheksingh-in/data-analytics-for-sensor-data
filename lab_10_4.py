# Fitting a line on earlier data
x = [1, 2, 3, 4, 5, 6, 7, 8]
k = 4
import numpy as np
obs = [3,5,8,9,11,13,17,20]
m,b = np.polyfit(x[:k],obs[:k],1)
y = [m*v+b for v in x]
for i,v in enumerate(y):
    print(i, round(float(v),4))
