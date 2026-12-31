# Routing topics to consumers
x = [1, 2, 3, 4, 5, 6, 7, 8]
k = 3
topics = [f"plant/{v%k}/{v}/temp"
          for v in x]
y = [int(s.split("/")[1]) for s in topics]
for i,v in enumerate(y):
    print(i, round(float(v),4))
