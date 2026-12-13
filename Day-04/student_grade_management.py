def calculate_average(m1, m2, m3):
    return (m1 + m2 + m3) / 3


def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "Fail"


print("===== STUDENT GRADE MANAGEMENT SYSTEM =====")

name = input("Enter student name: ")

m1 = float(input("Enter Subject 1 marks: "))
m2 = float(input("Enter Subject 2 marks: "))
m3 = float(input("Enter Subject 3 marks: "))

if any(mark < 0 or mark > 100 for mark in [m1, m2, m3]):
    print("Invalid marks! Enter marks between 0 and 100.")
else:
    average = calculate_average(m1, m2, m3)
    grade = calculate_grade(average)

    print("\n===== STUDENT REPORT =====")
    print("Student Name:", name)
    print("Subject 1:", m1)
    print("Subject 2:", m2)
    print("Subject 3:", m3)
    print("Average:", round(average, 2))
    print("Grade:", grade)