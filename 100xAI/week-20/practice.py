# 100x AI   /   Week 20   /   Detect an interaction
# Does one extra module help equally under both data settings?

original = (70, 73)
more_data = (78, 85)
gains = []
for before, after in (original, more_data):
    gains.append(after - before)
print(*gains, gains[1] - gains[0])

# Expected output: 3 7 4
