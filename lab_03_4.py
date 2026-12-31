# Remembering state in a loop
x = [0, 1, 1, 0, 1, 1, 1, 1]
k = 3
run = 0
y = []
for v in x:
    run = run+1 if v else 0
    y.append(int(run >= k))
for i,v in enumerate(y):
    print(i, round(float(v),3))
