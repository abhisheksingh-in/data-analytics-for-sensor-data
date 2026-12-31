# Counting completed abnormal blocks
x = [1, 1, 1, 1, 4, 4, 5, 5]
k = 3
run = 0
y = []
for i,v in enumerate(x):
    if i%2==1:
        run = run+1 if v>k else 0
    y.append(run)
for i,v in enumerate(y):
    print(i, round(float(v),4))
