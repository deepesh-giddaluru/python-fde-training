class Employee:

    company = "Tech Solutions"

    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

    def display(self):
        print("\nEmployee ID:", self.emp_id)
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Company:", Employee.company)


class Manager(Employee):

    def __init__(self, emp_id, name, salary, department):
        super().__init__(emp_id, name, salary)
        self.department = department

    def display(self):
        super().display()
        print("Department:", self.department)


manager = Manager(101, "Deepesh", 50000, "AI Engineering")

manager.display()