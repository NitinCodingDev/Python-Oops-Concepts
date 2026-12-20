# Super keyboard is used when we want to access the parent constructor and methods


class Phone:
    def __init__(self, price, brand, camera):
        print("Inside the parent class")
        self.price = price
        self.brand = brand
        self.camera = camera


class SmartPhone(Phone):
    print("Inside the child class")

    def __init__(self, price, brand, camera, os, ram):
        super().__init__(
            price, brand, camera
        )  # this will invoke the parent constructor
        self.os = os
        self.ram = ram


os = SmartPhone(100000, "Apple", "102mp", "m2", 16)

print(os.ram)
print(os.brand)
