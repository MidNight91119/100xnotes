# 100x AI   /   Week 24   /   Measure a parallel trace
# How much wall time do these overlapping spans cover?

spans = [(0, 300), (0, 500)]
start = min(a for a, b in spans)
end = max(b for a, b in spans)
work = sum(b - a for a, b in spans)
print(end - start, work)

# Expected output: 500 800
