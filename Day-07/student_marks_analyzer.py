from functools import reduce

marks = [85, 90, 35, 75, 60, 40, 95]

# Square of every mark
squares = list(map(lambda x: x ** 2, marks))

# Filter passed marks
passed = list(filter(lambda x: x >= 40, marks))

# Calculate total
total = reduce(lambda a, b: a + b, marks)

# Calculate average
average = total / len(marks)

print("Student Marks:", marks)
print("Squared Marks:", squares)
print("Passed Marks:", passed)
print("Total Marks:", total)
print("Average Marks:", average)