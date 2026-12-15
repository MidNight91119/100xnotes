# 100x AI   /   Week 02   /   Check a sigmoid derivative
# How closely does a centered slope match the analytic derivative?

from math import exp
def sigmoid(x):
    return 1 / (1 + exp(-x))
h = 0.0001
p = sigmoid(0)
slope = (sigmoid(h) - sigmoid(-h)) / (2 * h)
print(p * (1 - p), round(slope, 6))

# Expected output: 0.25 0.25
