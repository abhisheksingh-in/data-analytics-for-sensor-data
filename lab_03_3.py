# Dictionaries for multiple devices
x = [10, 20, 11, 21, 12, 22, 13, 23]
k = 0
offset = {"A":1,"B":k}
y = []
for i,v in enumerate(x):
    key = "AB"[i%2]
    y.append(v+offset[key])
for i,v in enumerate(y):
    print(i, round(float(v),4))
