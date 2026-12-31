# Buffering a disconnected gateway
x = [2, 2, 3, 4, 2, 1, 1, 1]
k = 6
q = 0
lost = 0
y = []
for i,v in enumerate(x):
    q = max(0,q+v-4*(i>=3))
    lost += max(0,q-k)
    q = min(q,k)
    y.append(q)
for i,v in enumerate(y):
    print(i, round(float(v),4))
print("lost", lost)
