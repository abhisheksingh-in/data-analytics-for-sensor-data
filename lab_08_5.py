# Reporting an interval near a limit
x = [7, 8, 8.5, 9, 9.5, 10, 10.5, 11]
k = 2
u = 0.4
y = [v+k*u for v in x]
for i,v in enumerate(y):
    print(i, round(float(v),4))
