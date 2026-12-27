def add_numbers(*args):

    total = 0

    for number in args:
        total += number

    return total


print(add_numbers(10, 20))
print(add_numbers(10, 20, 30, 40))