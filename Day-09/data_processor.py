def generate_numbers(limit):

    for number in range(1, limit + 1):
        yield number


def process_numbers(numbers):

    total = 0
    count = 0

    for number in numbers:
        if number % 2 == 0:
            total += number
            count += 1

    return total, count


numbers = generate_numbers(100000)

total, count = process_numbers(numbers)

print("Total even numbers:", count)
print("Sum of even numbers:", total)