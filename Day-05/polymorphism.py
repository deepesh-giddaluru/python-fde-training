class Car:

    def start(self):
        print("Car starts with a key")


class ElectricCar:

    def start(self):
        print("Electric car starts with a button")


car1 = Car()
car2 = ElectricCar()

car1.start()
car2.start()