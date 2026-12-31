# Reshaping interleaved channels
x = [1, 10, 2, 20, 3, 30, 4, 40, 5, 50, 6,
     60]
k = 1
import numpy as np
frames = np.array(x).reshape(-1,2)
scaled = frames * [1,k]
y = scaled.ravel()
for i,v in enumerate(y):
    print(i, round(float(v),4))
