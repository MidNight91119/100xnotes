# 100x AI   /   Week 01   /   Greedy choices can lose
# Does the best first token also begin the most likely two-token path?

first = {"A": 0.6, "B": 0.4}
best_next = {"A": 0.55, "B": 0.9}
scores = {}
for key in first:
    scores[key] = first[key] * best_next[key]
best = max(scores, key=scores.get)
print(best, round(scores[best], 2))

# Expected output: B 0.36
