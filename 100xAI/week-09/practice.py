# 100x AI   /   Week 09   /   Filter before truncation
# How many current passages survive each search order?

ranked = [(2023, 'A'), (2025, 'B'), (2025, 'C')]
k = 2
late = [doc for year, doc in ranked[:k] if year == 2025]
early = [doc for year, doc in ranked if year == 2025]
print(len(late), len(early[:k]))

# Expected output: 1 2
