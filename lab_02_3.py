# Decoding text from a logger
x = [7, 12, 9, 18, 24, 31, 8, 0]
k = 2
lines = ["A,"+str(v) for v in x]
y = []
for line in lines:
    name,raw = line.split(",",1)
    y.append(float(raw)-k)
for i,v in enumerate(y):
    print(i, round(float(v),4))
