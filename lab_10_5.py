# Scoring a rolling forecast
x = [4, 5, 4, 6, 8, 10, 9, 8]
k = 3
y = []
for i,v in enumerate(x):
    w = x[max(0,i-k):i]
    pred = sum(w)/len(w) if w else 4
    y.append(v-pred)
for i,v in enumerate(y):
    print(i, round(float(v),4))
