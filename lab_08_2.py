# Two-point sensitivity
x = [2, 4, 6, 8, 10, 12, 14, 16]
k = 14
if k <= 0:
    raise ValueError("check span")
y = [(v-2)*70/k for v in x]
for i,v in enumerate(y):
    print(i, round(float(v),4))
