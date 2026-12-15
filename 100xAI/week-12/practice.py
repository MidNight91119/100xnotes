# 100x AI   /   Week 12   /   Weight losses by target count
# Which perplexity accounts for the number of scored tokens?

from math import exp, log
chunks = [(2, log(2)), (6, log(8))]
equal = sum(loss for n, loss in chunks) / len(chunks)
tokens = sum(n for n, loss in chunks)
pooled = sum(n * loss for n, loss in chunks) / tokens
print(round(exp(equal), 2), round(exp(pooled), 2))

# Expected output: 4.0 5.66
