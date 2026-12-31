# A typical value for a noisy channel
x = [10, 11, 10, 10, 48, 11, 10, 9]
k = 20
total = 0
y = []
for i,v in enumerate(x,1):
    total += min(v,k)
    y.append(total/i)
for i,v in enumerate(y):
    print(i, round(float(v),3))
