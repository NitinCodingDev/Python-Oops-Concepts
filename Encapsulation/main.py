# public class
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


emp = Employee("Nitin", 30000)
print(emp.name)
print(emp.salary)


# protected class
class Car:
    def __init__(self, name, price, serialNumber):
        # ? Public
        self.name = name
        # ? Protected
        self._price = price
        # ? Private
        self.__serialNumber = serialNumber


class SubCar(Car):
    def show_price(self):
        # accessible in subclass
        print("Price: ", self._price)
        print("Serial Number: ", self.__serialNumber)


car1 = SubCar("Mauriti", 400000, "JK201BC")


car1.__serialNumber()
