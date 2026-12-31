# Separating overlapping windows
x = [0, 1, 2, 3, 4, 5, 6, 7]
k = 3
split = 6
y = [int(i+k<=split) for i in x]
for i,v in enumerate(y):
    print(i, round(float(v),4))
