# What does a reading represent?
x = [19, 20, 20, 21, 24, 26, 23, 20]
k = 21
y = [max(0, v-k) for v in x]
for i,v in enumerate(y):
    print(i, round(float(v),4))
