# Distinguishing a spike from a step
x = [2, 2, 9, 2, 2, 7, 7, 7]
k = 3
y = [0]*len(x)
for i in range(1,len(x)-1):
    near = max(x[i-1],x[i+1])
    y[i] = int(x[i]-near > k)
for i,v in enumerate(y):
    print(i, round(float(v),4))
