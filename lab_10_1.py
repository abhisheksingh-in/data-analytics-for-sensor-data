# Extracting peak-to-peak amplitude
x = [2, 5, 1, 4, 8, 3, 2, 2]
k = 3
y = []
for i in range(len(x)):
    w = x[max(0,i-k+1):i+1]
    y.append(max(w)-min(w))
for i,v in enumerate(y):
    print(i, round(float(v),4))
