#dict
students = {
    "Charan": 85,
    "Rahul": 45,
    "Ujwal": 95,
    "Danesh": 65
}

grades = {
    name: "Pass" if marks >= 50 else "Fail"
    for name, marks in students.items()
}

print(grades)

#set
students = [
    "Charan", "Rahul", "Charan",
    "Ujwal", "Rahul", "Danesh"
]

unique_students = {name for name in students}

print(unique_students)
