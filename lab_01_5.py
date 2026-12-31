# Putting a price on inspection
x = [2, 8, 12, 20, 35, 50, 65, 90]
k = 15
y = []
for risk in x:
    avoided = 100*(risk/100)
    y.append(max(0,avoided-k))
for i,v in enumerate(y):
    print(i, round(float(v),4))
