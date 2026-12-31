# Summarising at the edge
x = [40, 41, 40, 43, 45, 40, 42, 44]
k = 3
y = []
for i in range(1,len(x)+1):
    send = i%k==0 or i==len(x)
    y.append(32 if send else 0)
saved = sum(x)-sum(y)
for i,v in enumerate(y):
    print(i, round(float(v),4))
print("saved", saved)
