number = int(input("Enter a number: "))

if number > 0:
    print("Positive number")
elif number < 0:
    print("Negative number")
else:
    print("Zero")


marks = int(input("Enter your marks: "))

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
elif marks >= 40:
    print("Pass")
else:
    print("Fail")


age = int(input("Enter your age: "))

if age >= 18:
    if age >= 21:
        print("Eligible for this age category")
    else:
        print("Adult, but below 21")
else:
    print("Minor")