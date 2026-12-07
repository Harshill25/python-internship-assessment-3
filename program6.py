class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def show_balance(self):
        print("Balance:", self.balance)


class SavingsAccount(BankAccount):
    def add_interest(self):
        interest = self.balance * 0.05
        self.balance += interest
        print("Savings Interest Added:", interest)


class CurrentAccount(BankAccount):
    def withdraw(self, amount):
        self.balance -= amount
        print("Withdrawn:", amount)


savings = SavingsAccount(10000)
current = CurrentAccount(15000)

savings.add_interest()
savings.show_balance()

current.withdraw(2000)
current.show_balance()