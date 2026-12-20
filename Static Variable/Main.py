class Employee:
    counter = 1

    def __init__(self, amount, owner):
        self.sno = Employee.counter
        self.amount = amount
        self.owner = owner

        Employee.counter += 1

    def display(self):
        print(f"Owner name is: {self.owner} and has a balance of {self.amount}")


c1 = Employee(34, "Nitin")
c2 = Employee(35, "Rohit")
c3 = Employee(36, "Kartik")

print(c3.sno)
