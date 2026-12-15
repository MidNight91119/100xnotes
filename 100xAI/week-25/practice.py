# 100x AI   /   Week 25   /   Verify a proposed point
# Which points land inside this half-open target?

x, y, w, h = 100, 40, 60, 40
def inside(px, py):
    return x <= px < x + w and y <= py < y + h
points = [(130, 60), (160, 60), (110, 80)]
print([inside(*p) for p in points])

# Expected output: [True, False, False]
