class Student:
    def display(self):
        print("Welcome to Python FDE Training")


student1 = Student()

student1.display()

class Student:
    def display(self, name, age):
        print("Name:", name)
        print("Age:", age)


student1 = Student()

student1.display("Deepesh", 19)