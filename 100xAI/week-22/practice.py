# 100x AI   /   Week 22   /   Trace a ready set
# After A and B finish, is D ready in the diamond graph?

parents = {"A": set(), "B": {"A"}, "C": {"A"},
           "D": {"B", "C"}}
done = {"A", "B"}
pending = set(parents) - done
ready = [s for s in pending if parents[s] <= done]
print(*sorted(ready))

# Expected output: C
