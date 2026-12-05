students = []

student1 = {
    "name": "Deepesh",
    "roll_number": 101,
    "marks": [85, 90, 95]
}

students.append(student1)

print("Student Records:")

for student in students:
    print("Name:", student["name"])
    print("Roll Number:", student["roll_number"])
    print("Marks:", student["marks"])
    print("Average:", sum(student["marks"]) / len(student["marks"]))