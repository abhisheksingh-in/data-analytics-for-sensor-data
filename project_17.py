x = [1, 3, 1, 3, -2, 6, -3, 7]

# Removing the stationary bias
k = 2
y = [v-k for v in x]
print("Dynamic",y)
x = list(y)
assert x == [-1, 1, -1, 1, -4, 4, -5, 5]

# Calculating block vibration
k = 1
from math import sqrt
y = []
for i in range(0,len(x),2):
    a,b = x[i:i+2]
    rms = k*sqrt((a*a+b*b)/2)
    y.extend([rms,rms])
print("Block RMS",y)
x = list(y)
assert x == [1, 1, 1, 1, 4, 4, 5, 5]

# Normalising by operating state
k = 1
if k<=0:
    raise ValueError("invalid reference")
y = [v/k for v in x]
print("Ratio",y)
x = list(y)
assert x == [1, 1, 1, 1, 4, 4, 5, 5]

# Counting completed abnormal blocks
k = 3
run = 0
y = []
for i,v in enumerate(x):
    if i%2==1:
        run = run+1 if v>k else 0
    y.append(run)
print("Run count",y)
x = list(y)
assert x == [0, 0, 0, 0, 0, 1, 1, 2]

# Producing a service ticket
k = 2
prev = 0
y = []
for n in x:
    y.append(int(prev<k<=n))
    prev = n
print("Ticket",y)
