x = [500, 550, 650, 850, 1050, 1150, 950,
     750]

# Aligning two room monitors
k = 50
y = [v-k for v in x]
print("CO₂ ppm",y)
x = list(y)
assert x == [450, 500, 600, 800, 1000, 1100, 900, 700]

# Estimating indoor enrichment
k = 420
y = [v-k for v in x]
print("Delta ppm",y)
x = list(y)
assert x == [30, 80, 180, 380, 580, 680, 480, 280]

# Selecting occupied intervals
k = 3
people = [0,1,3,5,6,4,2,0]
keep = [n>=k for n in people]
y = [v if ok else -1
     for v,ok in zip(x,keep)]
print("Selected",y)
x = list(y)
assert x == [-1, -1, 180, 380, 580, 680, -1, -1]

# Counting sustained elevations
k = 400
run = 0
y = []
for v in x:
    run = run+10 if v>k else 0
    y.append(run)
print("Run min",y)
x = list(y)
assert x == [0, 0, 0, 0, 10, 20, 0, 0]

# Estimating review workload
k = 15
y = []
before = 0
for minutes in x:
    y.append(int(before<k<=minutes))
    before = minutes
print("Review start",y)
