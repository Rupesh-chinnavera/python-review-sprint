from bank_models.BankAccount import BankAccount

class CheckingAccount(BankAccount):
    def __init__(self, account_number, owner_name, balance=0.0):
        super().__init__(account_number, owner_name, balance)
        self.overdraft_limit = 100

    def withdraw(self, amount):
        if amount > 0:
            if self.balance + self.overdraft_limit >= amount:
                if self.balance < amount:
                    self.balance -= amount + 25
                    return True
                else:
                    self.balance -= amount
                    return True
            else:
                return False
        else:
            return False
