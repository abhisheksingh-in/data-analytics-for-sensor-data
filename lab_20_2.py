# Recovering average demand
x = [500, 600, 700, 900, 1200, 1400, 1000,
     800]
k = 15
hours = k/60
y = [round(e/1000/hours,4) for e in x]
for i,v in enumerate(y):
    print(i, round(float(v),4))
