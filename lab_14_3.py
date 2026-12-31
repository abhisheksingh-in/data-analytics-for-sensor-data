# Adaptive sampling intervals
x = [0, 1, 4, 8, 2, 1, 0, 6]
k = 3
y = [1 if d>=k else 5 for d in x]
duration = sum(y)
for i,v in enumerate(y):
    print(i, round(float(v),4))
print("duration", duration)
