# Deciding whether to scale
x = [0, 0, 0, 0, 0, 0.25, 0.25, 0]
k = 3
y = [v*k for v in x]
net = sum(y)-2
for i,v in enumerate(y):
    print(i, round(float(v),4))
print("net", net)
