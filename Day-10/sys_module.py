import sys

print("Python Version:")
print(sys.version)

import sys

print("Program Name:", sys.argv[0])

print("Arguments:", sys.argv[1:])

import sys

age = 15

if age < 18:
    print("Access denied")
    sys.exit()

print("Access granted")