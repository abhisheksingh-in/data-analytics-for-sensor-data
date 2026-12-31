# Window views and local averages
x = [2, 2, 2, 10, 10, 10, 2, 2]
k = 3
import numpy as np
from numpy.lib.stride_tricks import (
    sliding_window_view as windows)
a = np.pad(x,(k-1,0),mode="edge")
y = windows(a,k).mean(axis=1)
for i,v in enumerate(y):
    print(i, round(float(v),4))
