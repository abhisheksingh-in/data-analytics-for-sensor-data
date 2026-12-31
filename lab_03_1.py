# Branching on channel status
x = [0, 3, 4, 8, 12, 20, 21, 24]
k = 20
y = []
for v in x:
    if v < 4:
        y.append(-1)
    elif v > k:
        y.append(1)
    else:
        y.append(0)
for i,v in enumerate(y):
    print(i, round(float(v),4))
