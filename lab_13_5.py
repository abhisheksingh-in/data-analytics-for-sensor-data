# Trading freshness for completeness
x = [1, 4, 8, 12, 15, 24, 31, 50]
k = 15
y = [int(0<=age<=k) for age in x]
coverage = sum(y)/len(y)
for i,v in enumerate(y):
    print(i, round(float(v),4))
print("coverage", coverage)
