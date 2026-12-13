class Employee:

    company = "Google"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Employee:", self.name)
        print("Salary:", self.salary)
        print("Company:", Employee.company)


emp1 = Employee("Deepesh", 50000)
emp2 = Employee("Rahul", 60000)

emp1.display()
print()

emp2.display()