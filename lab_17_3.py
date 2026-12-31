# Normalising by operating state
x = [1, 1, 1, 1, 4, 4, 5, 5]
k = 1
if k<=0:
    raise ValueError("invalid reference")
y = [v/k for v in x]
for i,v in enumerate(y):
    print(i, round(float(v),4))
