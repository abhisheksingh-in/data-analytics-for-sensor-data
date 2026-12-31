x = [4.5, 5.5, 7.5, 9.5, 10.5, 9.5, 6.5,
     5.5]

# Receiving a shipment log
k = 0.5
assert len(x)==8
y = [v-k for v in x]
print("Corrected °C",y)
x = list(y)
assert x == [4, 5, 7, 9, 10, 9, 6, 5]

# Measuring positive departure
k = 7
y = [max(v-k,0) for v in x]
print("Excess °C",y)
x = list(y)
assert x == [0, 0, 0, 2, 3, 2, 0, 0]

# Integrating the warm interval
k = 5
y = [v*k for v in x[:-1]]+[0]
print("Degree-min",y)
x = list(y)
assert x == [0, 0, 0, 10, 15, 10, 0, 0]

# Accumulating evidence over a trip
k = 10
from itertools import accumulate
y = list(accumulate(x,initial=k))[1:]
print("Total dose",y)
x = list(y)
assert x == [10, 10, 10, 20, 35, 45, 45, 45]

# Issuing a review record
k = 40
y = [int(v>k) for v in x]
first = next((i for i,a in enumerate(y)
              if a),None)
print("Review",y)
