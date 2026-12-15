# 100x AI   /   Week 04   /   Shift an attention row
# How much does adding 1,000 to every score change the weighted output?

from math import exp, log
def mix(offset):
    scores = [offset + log(3), offset]
    weights = [exp(s - max(scores)) for s in scores]
    a, b = weights
    return round((a * 1 + b * 9) / (a + b), 4)
print(mix(0), mix(1000))

# Expected output: 3.0 3.0
