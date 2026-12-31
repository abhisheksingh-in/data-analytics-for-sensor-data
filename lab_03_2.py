# Functions with explicit arguments
x = [1, 3, 5, 7, 9, 11, 13, 15]
k = 0.3
def torque(force,arm):
    return force*arm

y = [torque(v,k) for v in x]
for i,v in enumerate(y):
    print(i, round(float(v),4))
