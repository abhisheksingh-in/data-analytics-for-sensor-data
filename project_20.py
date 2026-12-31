x = [10500, 11100, 11800, 12700, 13900,
     15300, 16300, 17100]

# Converting interval registers
k = 10000
prev = k
y = []
for v in x:
    if v<prev:
        raise ValueError("register reset")
    y.append(v-prev)
    prev = v
print("Energy Wh",y)
x = list(y)
assert x == [500, 600, 700, 900, 1200, 1400, 1000, 800]

# Recovering average demand
k = 15
hours = k/60
y = [round(e/1000/hours,4) for e in x]
print("Power kW",y)
x = list(y)
assert x == [2, 2.4, 2.8, 3.6, 4.8, 5.6, 4, 3.2]

# Forecasting the next interval
k = 0.5
a = b = 2
y = []
for v in x:
    y.append(round(b+k*(b-a),3))
    a,b = b,v
print("Forecast kW",y)
x = list(y)
assert x == [2, 2, 2.6, 3, 4, 5.4, 6, 3.2]

# Simulating a flexible load
k = 4
y = [round(min(1,max(0,v-k))*0.25,4)
     for v in x]
print("Shift kWh",y)
x = list(y)
assert x == [0, 0, 0, 0, 0, 0.25, 0.25, 0]

# Deciding whether to scale
k = 3
y = [v*k for v in x]
net = sum(y)-2
print("Gross benefit",y)
print("Net", net)
