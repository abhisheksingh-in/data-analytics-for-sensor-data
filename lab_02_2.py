# Numbers, division and resolution
x = [0, 1, 2, 255, 511, 512, 800, 1023]
k = 2.5
top = 2**10 - 1
y = [code/top*k for code in x]
for i,v in enumerate(y):
    print(i, round(float(v),6))
