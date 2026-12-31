# A baseline that learns slowly
x = [10, 10, 11, 12, 13, 14, 15, 15]
k = 0.2
b = 10
y = []
for v in x:
    e = v-b
    y.append(e)
    b += k*e
for i,v in enumerate(y):
    print(i, round(float(v),4))
