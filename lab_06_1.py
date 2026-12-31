# Showing a gap honestly
x = [2, 3, 4, 8, 7, 6, 5, 4]
k = 3
import matplotlib.pyplot as plt
a = list(x)
a[k] = float("nan")
fig,ax = plt.subplots()
ax.plot(a,"ko-")
ax.set(xlabel="Sample",ylabel="Level (m)")
fig.savefig("level.png")
plt.close(fig)
y = [-1 if i==k else v
     for i,v in enumerate(x)]
for i,v in enumerate(y):
    print(i, round(float(v),4))
