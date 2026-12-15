# 100x AI   /   Week 14   /   When a raw win loses its margin
# Which pair improves relative to the reference policy?

policy = [2, -1]
reference = [3, -3]
changes = []
for now, before in zip(policy, reference):
    changes.append(now - before)
print(changes)

# Expected output: [-1, 2]
