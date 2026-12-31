# Producing a service ticket
x = [0, 0, 0, 0, 0, 1, 1, 2]
k = 2
prev = 0
y = []
for n in x:
    y.append(int(prev<k<=n))
    prev = n
for i,v in enumerate(y):
    print(i, round(float(v),4))
