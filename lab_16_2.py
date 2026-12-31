# Measuring positive departure
x = [4, 5, 7, 9, 10, 9, 6, 5]
k = 7
y = [max(v-k,0) for v in x]
for i,v in enumerate(y):
    print(i, round(float(v),4))
