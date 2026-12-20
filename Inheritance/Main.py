# Parent class
class Employee:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(f"Employee name is: {self.name} and age is: {self.age}")


# Child class
class Manager(Employee):
    def praise(self):
        print(f"{self.name} has done a terminendious job when he is just {self.age}")


c1 = Manager("Nitin", 24)

c1.praise()


# Mutlilevel Inheritance


class Car:
    def Review(self):
        print("Car Customer Review.")


class Details(Car):
    def __init__(self, price, brand, model, year):
        print("Inside Details Constructor")
        self.__price = price
        self.brand = brand
        self.model = model
        self.year = year

    def buy(self):
        print("Buying a phone")


class ElectricCars(Details):
    pass


car1 = ElectricCars(1000000000, "Mercedes", "S1", 2025)
car2 = Details(10000, "Alto", "Maurati", 2024)

car1.buy()

# Multiple Inheritance


class Company:
    def __init__(self, place, turnover, members):
        self.place = place
        self.turnover = turnover
        self.members = members

    def buy(self):
        print("Buying the company")


class Product:
    def buy(self):
        print("Buying the Product")


class Return(Company, Product):
    pass


s = Return("USA", 23123123, 100)

s.buy()
