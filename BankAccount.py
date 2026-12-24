class BankAccount:
    def __init__(self, account_number, owner_name, balance=0.0):
        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = balance
    def deposit(self, amount):
        if amount <= 0:
            return False
        else:
            self.balance += amount
            return True
    def withdraw(self, amount):
        if self.balance <= 0:
            return False
        elif amount < 0:
            return False

        elif self.balance < amount:
            return False
        else:
            self.balance -= amount
            return True


