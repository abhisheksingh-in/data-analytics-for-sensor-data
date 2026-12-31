# Watermarks for late data
x = [1, 4, 2, 8, 5, 9, 7, 12]
k = 2
largest = float("-inf")
y = []
for t in x:
    y.append(int(t < largest-k))
    largest = max(largest,t)
for i,v in enumerate(y):
    print(i, round(float(v),4))
