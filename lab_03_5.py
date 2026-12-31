# Testing a boundary condition
x = [0, 45, 90, 135, 180, 225, 270, 360]
k = 0
def wrap(a):
    return a % 360
y = [wrap(a+k) for a in x]
assert y[0] == y[-1]
assert all(0<=a<360 for a in y)
for i,v in enumerate(y):
    print(i, round(float(v),4))
