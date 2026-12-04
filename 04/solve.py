with open("input.txt", "r") as f:
    codes = f.read().strip().split("\n")

n_i = 0

for c in codes:
    found = False
    i_length = 1

    while not found and i_length < len(c):
        unique_substrings = set()
        for i in range(0, len(c), i_length):
            curr_sub = c[i:i + i_length]
            if len(curr_sub) < i_length:
                curr_sub += "?" * (i_length - len(curr_sub))
            unique_substrings.add(curr_sub)
        found = True
        for i in range(i_length):
            unique_chars = set([s[i] for s in unique_substrings])
            if len(unique_chars) > 2 or len(unique_chars) > 1 and "?" not in unique_chars:
                found = False
                break
        if not found:
            i_length += 1

    n_i += i_length

print(n_i)

big_code = "".join(codes)

found = False
i_length = 1

while not found and i_length < len(big_code):
    unique_substrings = set()
    for i in range(0, len(big_code), i_length):
        curr_sub = big_code[i:i + i_length]
        if len(curr_sub) < i_length:
            curr_sub += "?" * (i_length - len(curr_sub))
        unique_substrings.add(curr_sub)
    found = True
    for i in range(i_length):
        unique_chars = set([s[i] for s in unique_substrings])
        if len(unique_chars) > 2 or len(unique_chars) > 1 and "?" not in unique_chars:
            found = False
            break
    if not found:
        i_length += 1

print(i_length)
