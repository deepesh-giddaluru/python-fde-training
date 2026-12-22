class Grandfather:
    def grandfather_property(self):
        print("Grandfather property")


class Father(Grandfather):
    def father_property(self):
        print("Father property")


class Child(Father):
    def child_property(self):
        print("Child property")


obj = Child()

obj.grandfather_property()
obj.father_property()
obj.child_property()