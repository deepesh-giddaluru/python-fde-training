def greet(name):
    return f"Hello, {name}!"


def add(a, b):
    return a + b


def multiply(a, b):
    return a * b

import my_module

print(my_module.greet("Deepesh"))

print("Addition:", my_module.add(10, 20))

print("Multiplication:", my_module.multiply(5, 4))