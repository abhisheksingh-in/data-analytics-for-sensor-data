# Comparing a forecast with reality
x = [4, 5, 5, 8, 9, 8, 7, 6]
k = 6
y = [abs(v-k) for v in x]
mae = sum(y)/len(y)
for i,v in enumerate(y):
    print(i, round(float(v),4))
print("mae", mae)
