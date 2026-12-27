def generate_numbers():
    yield 10
    yield 20
    yield 30
    yield 40


numbers = generate_numbers()

for number in numbers:
    print(number)