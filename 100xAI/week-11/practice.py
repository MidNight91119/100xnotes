# 100x AI   /   Week 11   /   Combine partial results carefully
# What fraction of reviews were positive across both groups?

groups = [(2, 2), (1, 8)]
means = [wins / size for wins, size in groups]
equal = sum(means) / len(means)
hits = sum(wins for wins, size in groups)
total = sum(size for wins, size in groups)
print(round(equal, 2), round(hits / total, 2))

# Expected output: 0.56 0.3
