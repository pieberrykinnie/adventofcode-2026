from collections import Counter
from math import prod

with open("input.txt", "r") as f:
    data = f.read().strip().split("\n")

c = Counter(data)
most_commons = [int(x[0]) for x in c.most_common(3)]

print(prod(most_commons))

for k in c:
    c[k] *= -1

least_commons = [int(x[0]) for x in c.most_common(3)]

print(prod(least_commons))
