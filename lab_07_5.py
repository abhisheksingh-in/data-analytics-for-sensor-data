# Finding a frozen channel
x = [8, 8, 8, 8, 9, 10, 10, 10]
k = 4
last = None
n = 0
y = []
for v in x:
    n = n+1 if v==last else 1
    y.append(int(n>=k))
    last = v
for i,v in enumerate(y):
    print(i, round(float(v),4))
