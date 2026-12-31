# Gating a suspicious update
x = [10, 11, 10, 19, 11, 12, 13, 14]
k = 3
b = 10
y = []
for v in x:
    if abs(v-b)<=k:
        b += 0.5*(v-b)
    y.append(b)
for i,v in enumerate(y):
    print(i, round(float(v),4))
