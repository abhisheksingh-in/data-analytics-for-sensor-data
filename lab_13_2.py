# Queueing at a single server
x = [0, 1, 2, 3, 10, 11, 12, 20]
k = 3
free = 0
y = []
for t in x:
    start = max(t,free)
    y.append(start-t)
    free = start+k
for i,v in enumerate(y):
    print(i, round(float(v),4))
