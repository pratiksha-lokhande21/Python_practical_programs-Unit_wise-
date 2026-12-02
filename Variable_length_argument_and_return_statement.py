def result(name, *marks, **details):
    total = sum(marks)
    avg = total / len(marks)
    highest = max(marks)

    print("Name:", name)
    print("Roll No:", details["roll"])
    print("Class:", details["class"])
    return total, avg, highest

t, a, h = result("Rahul", 80, 90, 85,
                 roll=101, **{"class": "MCA"})

print("Total:", t)
print("Average:", a)
print("Highest:", h)