import copy

student1 = {
    "name": "Charan",
    "marks": [80, 90, 85]
}

student2 = copy.deepcopy(student1)

student2["name"] = "Rahul"
student2["marks"].append(95)

print("Original:", student1)
print("Copied:", student2)

#deepcopy doesnt share same memory space