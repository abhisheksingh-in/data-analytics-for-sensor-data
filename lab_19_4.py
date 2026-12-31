# Counting sustained elevations
x = [-1, -1, 180, 380, 580, 680, -1, -1]
k = 400
run = 0
y = []
for v in x:
    run = run+10 if v>k else 0
    y.append(run)
for i,v in enumerate(y):
    print(i, round(float(v),4))
