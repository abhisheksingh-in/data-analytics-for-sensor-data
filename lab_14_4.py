# An accumulating drift score
x = [0, 1, -1, 2, 2, 2, 1, -2]
k = 1
s = 0
y = []
for e in x:
    s = max(0,s+e-k)
    y.append(s)
for i,v in enumerate(y):
    print(i, round(float(v),4))
