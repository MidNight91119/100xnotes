# 100x AI   /   Week 08   /   Catch a retry loop
# How many mock requests get through if an identical request is blocked?

cities = ["Pune", "Kochi", "Pune"]
seen = set()
reason = "finished"
for city in cities:
    request = ("lookup", city)
    if request in seen:
        reason = "repeated"
        break
    seen.add(request)
print(len(seen), reason)

# Expected output: 2 repeated
