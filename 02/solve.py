from collections import Counter

with open("input.txt", "r") as f:
    data = f.read().strip()

MAP = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
LEN = 6

def dist(curr, target):
    dist = target - curr
    if dist <= 0:
        dist += LEN
    return dist

curr = MAP["r"]
total_dist = 0

for c in data:
    total_dist += dist(curr, MAP[c])
    curr = MAP[c]

print(total_dist)

c = Counter(data)
res = 0
curr = "r"

for key in ["r", "v", "b", "g", "y", "o"]:
    if key in c:
        if curr == key:
            res += c[key] * 6
        else:
            res += dist(MAP[curr], MAP[key]) + (c[key] - 1) * 6
        curr = key

print(res)
