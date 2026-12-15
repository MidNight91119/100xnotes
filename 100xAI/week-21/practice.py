# 100x AI   /   Week 21   /   Test the approval edge
# How many times does each routing rule reach the tool node?

decisions = ["no", "yes", "no"]
fixed, gated = [], []
for reply in decisions:
    fixed.append("tools")
    node = "tools" if reply == "yes" else "end"
    gated.append(node)
print(fixed.count("tools"), gated.count("tools"))

# Expected output: 3 1
