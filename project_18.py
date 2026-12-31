x = [700, 680, 660, 640, 620, 600, 580, 560]

# Converting probe counts
k = 800
wet = 400
y = [100*(k-v)/(k-wet) for v in x]
print("Index %",y)
x = list(y)
assert x == [25, 30, 35, 40, 45, 50, 55, 60]

# Calculating a target deficit
k = 45
y = [max(0,k-v) for v in x]
print("Deficit",y)
x = list(y)
assert x == [20, 15, 10, 5, 0, 0, 0, 0]

# Estimating applied volume
k = 0.4
y = [round(k*d,3) for d in x]
requested = sum(y)
print("Demand L",y)
x = list(y)
assert x == [8, 6, 4, 2, 0, 0, 0, 0]

# Sharing a limited tank
k = 15
total = sum(x)
f = min(1,k/total) if total else 0
y = [v*f for v in x]
assert sum(y)<=k+1e-9
print("Allocated L",y)
x = list(y)
assert x == [6, 4.5, 3, 1.5, 0, 0, 0, 0]

# Preparing a manual watering route
k = 1.5
y = [litres/k for litres in x]
active = sum(y)
print("Minutes",y)
