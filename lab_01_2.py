# Counting events and samples
x = [3, 8, 9, 8, 4, 7, 9, 2]
k = 6
high = [v > k for v in x]
prev = [False] + high[:-1]
y = [int(a and not b)
     for a,b in zip(high,prev)]
for i,v in enumerate(y):
    print(i, round(float(v),4))
