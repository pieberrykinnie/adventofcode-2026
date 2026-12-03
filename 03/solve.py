with open("input.txt", "r") as f:
    map = f.read().strip().split("\n")

count = 0

for row in range(len(map)):
    for col in range(len(map[row])):
        if map[row][col] == "#":
            for diff in range(1, min(len(map) - row, len(map[row]) - col)):
                if map[row][col + diff] == "#" and map[row + diff][col] == "#" and map[row + diff][col + diff] == "#":
                    count += 1

print(count)

count_r = 0

for row in range(len(map)):
    for col in range(len(map[row])):
        if map[row][col] == "#":
            for diff in range(1, 2 * min(len(map), len(map[row]))):
                if row + diff >= len(map):
                    break
                for offset in range(diff):
                    if col + diff - offset >= len(map[row]) or row + diff - offset >= len(map):
                        continue
                    if col - offset < 0:
                        break
                    if map[row + offset][col + diff - offset] == "#" and map[row + diff - offset][col - offset] == "#" and map[row + diff][col + diff - 2 * offset] == "#":
                        count_r += 1

print(count_r)
