# 100x AI   /   Week 23   /   Find the storage savings
# How many unique chunks do two snapshots require?

v1 = set(range(10))
v2 = set(range(8))
v2.update([10, 11])
unique = v1.union(v2)
shared = v1.intersection(v2)
print(len(unique), len(shared))

# Expected output: 12 8
