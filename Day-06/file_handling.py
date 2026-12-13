file = open("student.txt", "w")

file.write("Name: Deepesh\n")
file.write("Branch: CSE\n")
file.write("Course: Python FDE Training\n")

file.close()

print("File created successfully!")

file = open("student.txt", "r")

content = file.read()

print(content)

file.close()


file = open("student.txt", "a")

file.write("Learning: Exception Handling\n")

file.close()

print("Data added successfully!")

with open("student.txt", "r") as file:
    content = file.read()

    print(content)