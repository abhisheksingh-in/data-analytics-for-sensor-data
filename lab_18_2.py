# Calculating a target deficit
x = [25, 30, 35, 40, 45, 50, 55, 60]
k = 45
y = [max(0,k-v) for v in x]
for i,v in enumerate(y):
    print(i, round(float(v),4))
