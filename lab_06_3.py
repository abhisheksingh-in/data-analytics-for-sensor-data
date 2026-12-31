# Reading a residual scatterplot
x = [1, 2, 3, 4, 5, 6, 7, 8]
k = 1
import seaborn as sns
import matplotlib.pyplot as plt
y = [1.1*v+2-k*v for v in x]
ax = sns.scatterplot(x=x,y=y,color="k")
ax.axhline(0,color="0.6")
ax.set(xlabel="Reference",ylabel="Error")
plt.savefig("errors.png")
plt.close()
for i,v in enumerate(y):
    print(i, round(float(v),4))
