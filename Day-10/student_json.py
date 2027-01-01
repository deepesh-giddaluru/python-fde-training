import json

student = {
    "name": "Deepesh",
    "branch": "CSE",
    "college": "KPRIT"
}

# Write JSON file
with open("student.json", "w") as file:
    json.dump(student, file, indent=4)

print("JSON file created successfully!")

# Read JSON file
with open("student.json", "r") as file:
    student_data = json.load(file)

print("Student Name:", student_data["name"])
print("Branch:", student_data["branch"])
print("College:", student_data["college"])