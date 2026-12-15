# 100x AI   /   Week 13   /   Find the first trained prediction
# Which earlier positions predict the labelled answer and stop?

labels = [-100, -100, -100, 8, 9]
active = []
for i, target in enumerate(labels[1:]):
    if target != -100:
        active.append((i, target))
print(active)

# Expected output: [(2, 8), (3, 9)]
