# Applying backpressure
x = [2, 5, 8, 7, 6, 2, 1, 1]
k = 6
q = pending = 0
y = []
for v in x:
    q = max(0,q-3)
    pending += v
    take = min(pending,k-q)
    q += take
    pending -= take
    y.append(pending)
for i,v in enumerate(y):
    print(i, round(float(v),4))
