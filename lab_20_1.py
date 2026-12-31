# Converting interval registers
x = [10500, 11100, 11800, 12700, 13900,
     15300, 16300, 17100]
k = 10000
prev = k
y = []
for v in x:
    if v<prev:
        raise ValueError("register reset")
    y.append(v-prev)
    prev = v
for i,v in enumerate(y):
    print(i, round(float(v),4))
