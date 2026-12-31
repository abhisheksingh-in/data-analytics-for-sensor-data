# Estimating review workload
x = [0, 0, 0, 0, 10, 20, 0, 0]
k = 15
y = []
before = 0
for minutes in x:
    y.append(int(before<k<=minutes))
    before = minutes
for i,v in enumerate(y):
    print(i, round(float(v),4))
