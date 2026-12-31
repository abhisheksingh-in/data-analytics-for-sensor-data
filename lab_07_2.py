# Measuring clock drift
x = [0, 10, 20, 30, 40, 50, 60, 70]
k = 0
y = [t*k/1000 for t in x]
for i,v in enumerate(y):
    print(i, round(float(v),4))
