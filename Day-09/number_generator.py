def generate_numbers(limit):

    for number in range(1, limit + 1):
        yield number


for value in generate_numbers(5):
    print(value)