# Amortising fixed work
x = [10, 20, 40, 80, 160, 320, 640, 1280]
k = 8
y = []
for n in x:
    calls = (n+k-1)//k
    y.append(20*calls+2*n)
for i,v in enumerate(y):
    print(i, round(float(v),4))
