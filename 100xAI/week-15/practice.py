# 100x AI   /   Week 15   /   Clip a win and a loss
# Does the same ratio limit both signs of advantage equally?

old, new = 0.25, 0.375
ratio = new / old
clipped = max(0.8, min(1.2, ratio))
terms = []
for adv in (1, -1):
    terms.append(min(ratio * adv, clipped * adv))
print(terms)

# Expected output: [1.2, -1.5]
