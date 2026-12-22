numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

doubled = list(map(lambda x: x * 2, numbers))

even = list(filter(lambda x: x % 2 == 0, numbers))

print("Doubled:", doubled)
print("Even:", even)