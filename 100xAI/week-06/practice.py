# 100x AI   /   Week 06   /   Move both clock hands
# With a quarter turn per slot, does shifting both positions change the score?

def turn(x, y, slot):
    for _ in range(slot % 4):
        x, y = -y, x
    return x, y
def score(i, j):
    a, b = turn(2, 1, i)
    c, d = turn(1, 0, j)
    return a*c + b*d
print(score(0, 1), score(3, 4), score(0, 2))

# Expected output: 1 1 -2
