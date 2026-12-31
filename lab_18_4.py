# Sharing a limited tank
x = [8, 6, 4, 2, 0, 0, 0, 0]
k = 15
total = sum(x)
f = min(1,k/total) if total else 0
y = [v*f for v in x]
assert sum(y)<=k+1e-9
for i,v in enumerate(y):
    print(i, round(float(v),4))
