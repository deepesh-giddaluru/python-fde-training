correct_username = "admin"
correct_password = "python123"

username = input("Enter username: ")
password = input("Enter password: ")

if username == correct_username and password == correct_password:
    print("Login successful!")
    print("Welcome to Python FDE Training.")
else:
    print("Invalid username or password.")