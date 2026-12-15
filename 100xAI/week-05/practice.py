# 100x AI   /   Week 05   /   Check a gradient without PyTorch
# Can two nearby forward passes recover the slope of a curved loss?

def loss(x):
    return (x - 3) ** 2
x, h = 5.0, 0.25
difference = loss(x + h) - loss(x - h)
slope = difference / (2 * h)
print(slope, 2.0 * (x - 3))

# Expected output: 4.0 4.0
