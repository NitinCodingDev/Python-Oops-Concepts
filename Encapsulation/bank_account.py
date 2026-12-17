class BankAccount:
    def __init__(self, initialAmount, accountHolder):
        self.__balance = initialAmount
        self.accountHolder = accountHolder

    # getting started
    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount should be greater than 0")
        else:
            self.__balance += amount
            print("Successfully Deposit: ", amount)


account = BankAccount(5000, "Nitin")
print("Account Name: ", account.accountHolder)
print("Account Balance: ", account.get_balance())
account.deposit(10000)
print("Account Balance: ", account.get_balance())
