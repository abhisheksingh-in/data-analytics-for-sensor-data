# Leakage between bins
x = [0, 1, 2, 3, 4, 5, 6, 7]
k = 1.5
import numpy as np
phase = 2*np.pi*k*np.array(x)/8
a = np.exp(1j*phase)
y = np.abs(np.fft.fft(a))/len(a)
for i,v in enumerate(y):
    print(i, round(float(v),4))
