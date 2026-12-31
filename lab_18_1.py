# Converting probe counts
x = [700, 680, 660, 640, 620, 600, 580, 560]
k = 800
wet = 400
y = [100*(k-v)/(k-wet) for v in x]
for i,v in enumerate(y):
    print(i, round(float(v),4))
