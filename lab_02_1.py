# A first script and its environment
x = [0, 10, 20, 30, 40, 50, 60, 70]
k = 0.5
y = []
for count in x:
    y.append(count * k)
for i,v in enumerate(y):
    print(i, round(float(v),4))
