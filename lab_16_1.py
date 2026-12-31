# Receiving a shipment log
x = [4.5, 5.5, 7.5, 9.5, 10.5, 9.5, 6.5,
     5.5]
k = 0.5
assert len(x)==8
y = [v-k for v in x]
for i,v in enumerate(y):
    print(i, round(float(v),4))
