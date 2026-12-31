# Integrating the warm interval
x = [0, 0, 0, 2, 3, 2, 0, 0]
k = 5
y = [v*k for v in x[:-1]]+[0]
for i,v in enumerate(y):
    print(i, round(float(v),4))
