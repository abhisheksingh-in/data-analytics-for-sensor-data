# Designing a diagnostic heat map
x = [20, 21, 24, 25, 20, 23, 29, 27, 21, 22,
     25, 26]
k = 22
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
y = np.array(x)-k
ax = sns.heatmap(y.reshape(3,4),
    cmap="Greys",vmin=-4,vmax=9,annot=True)
ax.set(xlabel="Column",ylabel="Shelf")
plt.savefig("rack.png")
plt.close()
for i,v in enumerate(y):
    print(i, round(float(v),4))
