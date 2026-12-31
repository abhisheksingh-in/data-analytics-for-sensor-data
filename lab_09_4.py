# A discrete spectrum
x = [0, 1, 2, 3, 4, 5, 6, 7]
k = 2
import numpy as np
a = np.cos(2*np.pi*k*np.array(x)/8)
y = np.abs(np.fft.fft(a))/len(a)
for i,v in enumerate(y):
    print(i, round(float(v),4))
