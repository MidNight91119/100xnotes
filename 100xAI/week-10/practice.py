# 100x AI   /   Week 10   /   Can a shortlist waste a slot?
# Which shortlist covers both required clues?

ranked = ['A', 'C', 'A', 'B']
required = {'A', 'B'}
unique = list(dict.fromkeys(ranked))
def recall(items):
    return len(required & set(items)) / len(required)
k = 3
print(recall(ranked[:k]), recall(unique[:k]))

# Expected output: 0.5 1.0
