# 100x AI   /   Week 03   /   Train one toy merge
# Which pair wins, and how many symbols does the first merge save?

from collections import Counter
words = ["inside", "ink", "inning"]
pairs = Counter()
for word in words:
    pairs.update(word[i:i+2] for i in range(len(word)-1))
pair, count = pairs.most_common(1)[0]
merged = [w.replace(pair, "*") for w in words]
print(pair, count, sum(map(len, merged)))

# Expected output: in 4 11
