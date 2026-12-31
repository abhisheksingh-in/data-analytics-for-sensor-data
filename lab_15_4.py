# Evaluating availability
x = [0, 1, 2, 3, 5, 8, 13, 21]
k = 2
y = [max(0,v-k) for v in x]
available = 1-sum(x)/1440
for i,v in enumerate(y):
    print(i, round(float(v),4))
print("available", available)
