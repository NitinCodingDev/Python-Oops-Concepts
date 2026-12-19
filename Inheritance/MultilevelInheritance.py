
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

# Multi Level Inheritance
class PremiumSavings(SavingAccounts):
    def __init__(self, owner, balance, interest_rate, bonus_rate):
        super().__init__(owner, balance, interest_rate)
        self.bonus_rate = bonus_rate

    def add_bonus(self):
        bonus = self.balance + self.bonus_rate / 100
        self.balance += bonus
        print(f"Bonus of {bonus} added. New Balance: {self.balance}")

# ----- Usuage -----



