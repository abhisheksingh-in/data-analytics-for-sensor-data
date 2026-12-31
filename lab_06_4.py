# Comparing distributions by shift
x = [41, 42, 43, 44, 40, 42, 44, 52]
k = 0
import seaborn as sns
import matplotlib.pyplot as plt
g = list("AAAABBBB")
y = [v+k*(a=="B") for a,v in zip(g,x)]
ax = sns.boxplot(x=g,y=y,color="white",
                 showfliers=False)
sns.stripplot(x=g,y=y,ax=ax,jitter=False,
              color="black")
ax.set(xlabel="Shift",ylabel="dB")
plt.savefig("shifts.png")
plt.close()
for i,v in enumerate(y):
    print(i, round(float(v),4))
