# Estimating applied volume
x = [20, 15, 10, 5, 0, 0, 0, 0]
k = 0.4
y = [round(k*d,3) for d in x]
requested = sum(y)
for i,v in enumerate(y):
    print(i, round(float(v),4))
print("requested", requested)
