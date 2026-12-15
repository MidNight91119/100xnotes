# 100x AI   /   Week 07   /   Predict from a tiny corpus
# Which letter follows a most often, and what is its estimated probability?

from collections import Counter
text = "ababacaba"
pairs = zip(text, text[1:])
counts = Counter(y for x, y in pairs if x == "a")
letter, n = counts.most_common(1)[0]
print(letter, n / sum(counts.values()))

# Expected output: b 0.75
