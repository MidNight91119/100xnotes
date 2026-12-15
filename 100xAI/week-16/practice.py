# 100x AI   /   Week 16   /   Find a lucky shortcut
# Which new lists expose a shortcut for finding the largest value?

cases = [[2, 5], [1, 3, 4], [7], [9, 3], [1, 6, 2]]
missed = []
for i, values in enumerate(cases, 1):
    guess = values[-1]
    if guess != max(values):
        missed.append(i)
print(len(cases) - len(missed), len(cases), missed)

# Expected output: 3 5 [4, 5]
