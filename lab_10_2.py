# Standardising against a baseline
x = [8, 9, 10, 11, 12, 13, 14, 15]
k = 1.5
if k <= 0:
    raise ValueError("flat baseline")
y = [(v-10)/k for v in x]
for i,v in enumerate(y):
    print(i, round(float(v),4))
