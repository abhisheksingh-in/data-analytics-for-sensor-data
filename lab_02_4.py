# Indexing a sequence
x = [100, 102, 105, 103, 104, 109, 110, 107]
k = 3
y = []
for i,v in enumerate(x):
    j = max(0,i-k)
    y.append(v-x[j])
for i,v in enumerate(y):
    print(i, round(float(v),4))
