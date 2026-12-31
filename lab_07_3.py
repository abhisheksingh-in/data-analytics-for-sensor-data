# Detecting missing sequence numbers
x = [0, 1, 2, 5, 6, 10, 11, 12]
k = 2
y = [0]
for a,b in zip(x,x[1:]):
    missing = max(0,b-a-1)
    y.append(max(0,missing-k))
for i,v in enumerate(y):
    print(i, round(float(v),4))
