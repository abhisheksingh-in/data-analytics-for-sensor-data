# Defining the positive class
x = [1, 3, 6, 8, 4, 7, 9, 2]
k = 5
truth = [0,0,1,0,0,1,1,0]
y = [int(v>=k) for v in x]
tp = sum(a*b for a,b in zip(y,truth))
for i,v in enumerate(y):
    print(i, round(float(v),4))
print("tp", tp)
