scores = [92, 74, 58, 35]
grades = []

for s in scores:

    if s >= 90:

        grades.append("A")

    elif s >= 70:

        grades.append("B")

    elif s >= 50:

        grades.append("C")

    else:

        grades.append("Fail")

words = ["Python", "SQL", "python", "GenAI", "sql"]
unique_lower = {w for w in words}
print(unique_lower)