# Balancing workers
x = [8, 2, 3, 7, 5, 1, 4, 6]
k = 3
import heapq
free = [0]*k
y = []
for v in x:
    end = heapq.heappop(free)+v
    heapq.heappush(free,end)
    y.append(end)
for i,v in enumerate(y):
    print(i, round(float(v),4))
