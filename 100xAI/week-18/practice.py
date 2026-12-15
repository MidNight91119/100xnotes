# 100x AI   /   Week 18   /   Recover the fact for a date
# Which room is valid on the two move dates?

rooms = [(1, 4, "A"), (4, 9, "B"), (9, 20, "C")]
answers = []
for day in (3, 4, 8, 9):
    for start, end, room in rooms:
        if start <= day < end:
            answers.append(room)
print(*answers)

# Expected output: A B B C
