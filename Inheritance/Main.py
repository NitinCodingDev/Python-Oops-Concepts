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
