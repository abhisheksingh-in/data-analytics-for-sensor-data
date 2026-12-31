# Forecasting the next interval
x = [2, 2.4, 2.8, 3.6, 4.8, 5.6, 4, 3.2]
k = 0.5
a = b = 2
y = []
for v in x:
    y.append(round(b+k*(b-a),3))
    a,b = b,v
for i,v in enumerate(y):
    print(i, round(float(v),4))
