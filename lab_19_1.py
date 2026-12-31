# Aligning two room monitors
x = [500, 550, 650, 850, 1050, 1150, 950,
     750]
k = 50
y = [v-k for v in x]
for i,v in enumerate(y):
    print(i, round(float(v),4))
