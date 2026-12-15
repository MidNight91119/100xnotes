# 100x AI   /   Week 00   /   Compare the mistakes
# How many errors do these equally accurate classifiers share?

truth = [1, 0, 0, 1]
a = [1, 1, 0, 1]
b = [1, 0, 0, 0]
def errors(pred):
    return {i for i in range(4) if pred[i] != truth[i]}
ea, eb = errors(a), errors(b)
print(4 - len(ea), 4 - len(eb), len(ea & eb))

# Expected output: 3 3 0
