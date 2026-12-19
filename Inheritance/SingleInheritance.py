# Inheritance allows a subsclass to drive attributes and behaviour from a parent class, prompting code resuse, hierarchical organization.


# - Single Inheritance -> One Parent

# - Multilevel Inheritance -> Child inherit from a parents, and another class inherit from that child.

# - Multiple Inheritance -> A child class inherits from more than one parent

# Hierarchical Inheritance -> Multiple child shares the same parent

# Hybrid Inheritance -> A mix of above type


# Parent class
class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance


    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited {amount}. New Balance: {self.balance}")

        else:
            print("Depsit Amount must be positive")


    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            print(f"Withdrew {amount}. Remaining Balance: {self.balance}")
        else:
            print("Invalid withdrawl amount.")

# Child class ->  Parent class

class SavingAccounts(Account):
    def __init__(self, owner, balance, interest_rate):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.balance + self.interest_rate / 100
        self.balance += interest
        print(f"Interest of {interest} added. New Balance: {self.balance}")

acc = SavingAccounts("Nitin", 450000000,5)
acc.deposit(500)
acc.add_interest()
acc.withdraw
