# Estimating a slope
x = [0, 1, 4, 9, 16, 25, 36, 49]
k = 0.5
y = []
for i in range(len(x)):
    a,b = max(0,i-1), min(len(x)-1,i+1)
    y.append((x[b]-x[a])/((b-a)*k))
for i,v in enumerate(y):
    print(i, round(float(v),4))
