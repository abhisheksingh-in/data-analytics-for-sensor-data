# Preparing a manual watering route
x = [6, 4.5, 3, 1.5, 0, 0, 0, 0]
k = 1.5
y = [litres/k for litres in x]
active = sum(y)
for i,v in enumerate(y):
    print(i, round(float(v),4))
print("active", active)
