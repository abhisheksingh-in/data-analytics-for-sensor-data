# Estimating indoor enrichment
x = [450, 500, 600, 800, 1000, 1100, 900,
     700]
k = 420
y = [v-k for v in x]
for i,v in enumerate(y):
    print(i, round(float(v),4))
