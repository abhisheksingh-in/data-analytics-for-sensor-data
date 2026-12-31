# Balancing error costs
x = [1, 3, 6, 8, 4, 7, 9, 2]
k = 5
truth = [0,0,1,0,0,1,1,0]
y = []
for v,t in zip(x,truth):
    alert = v>=k
    y.append(0 if alert==t else
             (10 if t else 2))
for i,v in enumerate(y):
    print(i, round(float(v),4))
