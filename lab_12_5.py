# Sizing state by active keys
x = [10, 20, 50, 100, 200, 500, 800, 1000]
k = 32
per_key = 64+8*k
y = [n*per_key/1024 for n in x]
for i,v in enumerate(y):
    print(i, round(float(v),4))
