try:
    number = int(input("Enter a number: "))
    print("Number:", number)

except ValueError:
    print("Please enter a valid integer!")

finally:
    print("Program execution completed.")

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = a / b

    print("Result:", result)

except ZeroDivisionError:
    print("Cannot divide by zero!")

except ValueError:
    print("Please enter valid numbers!")






try:
    numbers = [10, 20, 30]

    index = int(input("Enter index: "))

    print(numbers[index])

except IndexError:
    print("Index is out of range!")

except ValueError:
    print("Enter a valid integer!")

except Exception as error:
    print("Unexpected error:", error)