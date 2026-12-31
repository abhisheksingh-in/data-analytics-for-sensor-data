# Zero correction from a reference
x = [2, 3, 4, 5, 6, 7, 8, 9]
k = 2
y = [v-k for v in x]
for i,v in enumerate(y):
    print(i, round(float(v),4))
