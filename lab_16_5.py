# Issuing a review record
x = [10, 10, 10, 20, 35, 45, 45, 45]
k = 40
y = [int(v>k) for v in x]
first = next((i for i,a in enumerate(y)
              if a),None)
for i,v in enumerate(y):
    print(i, round(float(v),4))
print("first", first)
