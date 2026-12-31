# Choosing histogram bins
x = [1, 2, 2, 3, 5, 8, 9, 11]
k = 3
import matplotlib.pyplot as plt
y = [(v//k)*k for v in x]
fig,ax = plt.subplots()
ax.hist(x,bins=range(0,13,k),
        color="0.4",edgecolor="white")
ax.set(xlabel="Delay (ms)",ylabel="Count")
fig.savefig("bins.png")
plt.close(fig)
for i,v in enumerate(y):
    print(i, round(float(v),4))
