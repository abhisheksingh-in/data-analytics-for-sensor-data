# Changing gain with uncertainty
x = [10, 11, 10, 14, 15, 14, 15, 16]
k = 1
m,p = 10,1
y = []
for z in x:
    p += 0.2
    gain = p/(p+k)
    m += gain*(z-m)
    p *= 1-gain
    y.append(m)
for i,v in enumerate(y):
    print(i, round(float(v),4))
