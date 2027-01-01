import os

current_directory = os.getcwd()

print("Current Directory:", current_directory)

import os

folder_name = "Python_Projects"

if not os.path.exists(folder_name):
    os.mkdir(folder_name)
    print("Folder created successfully!")
else:
    print("Folder already exists!")

import os

files = os.listdir(".")

for file in files:
    print(file)

import os

file_name = "student.txt"

if os.path.exists(file_name):
    print("File exists")
else:
    print("File does not exist")