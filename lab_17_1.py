# Removing the stationary bias
x = [1, 3, 1, 3, -2, 6, -3, 7]
k = 2
y = [v-k for v in x]
for i,v in enumerate(y):
    print(i, round(float(v),4))
