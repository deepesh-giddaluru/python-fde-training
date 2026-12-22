class Parent:

    def display(self):
        print("Parent class method")


class Child(Parent):

    def display(self):
        super().display()
        print("Child class method")


obj = Child()

obj.display()