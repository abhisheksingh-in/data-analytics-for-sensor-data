# Releasing a new model cautiously
x = [2, 4, 3, 6, 5, 2, 1, 4]
k = 1
new = [1,3,5,5,3,4,2,3]
y = [int(b-a>k) for a,b in zip(x,new)]
for i,v in enumerate(y):
    print(i, round(float(v),4))
