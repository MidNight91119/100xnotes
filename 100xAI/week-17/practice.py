# 100x AI   /   Week 17   /   Two kinds of reliability
# How many tasks succeed at least once and how many succeed every time?

runs = [[1, 0, 0], [0, 0, 0], [1, 1, 1], [0, 1, 0]]
once = sum(any(row) for row in runs)
always = sum(all(row) for row in runs)
print(once, always)

# Expected output: 3 1
