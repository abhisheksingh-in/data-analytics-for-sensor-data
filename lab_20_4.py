# Simulating a flexible load
x = [2, 2, 2.6, 3, 4, 5.4, 6, 3.2]
k = 4
y = [round(min(1,max(0,v-k))*0.25,4)
     for v in x]
for i,v in enumerate(y):
    print(i, round(float(v),4))
