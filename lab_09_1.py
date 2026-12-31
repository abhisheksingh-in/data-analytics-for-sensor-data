# A recursive low-pass filter
x = [0, 0, 1, 1, 1, 1, 0, 0]
k = 0.5
s = x[0]
y = []
for v in x:
    s += k*(v-s)
    y.append(s)
for i,v in enumerate(y):
    print(i, round(float(v),4))
