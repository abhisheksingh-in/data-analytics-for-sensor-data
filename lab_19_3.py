# Selecting occupied intervals
x = [30, 80, 180, 380, 580, 680, 480, 280]
k = 3
people = [0,1,3,5,6,4,2,0]
keep = [n>=k for n in people]
y = [v if ok else -1
     for v,ok in zip(x,keep)]
for i,v in enumerate(y):
    print(i, round(float(v),4))
