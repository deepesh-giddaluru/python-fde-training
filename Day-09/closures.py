def outer_function(message):

    def inner_function():
        print(message)

    return inner_function


greet = outer_function("Welcome to Python FDE Training")

greet()