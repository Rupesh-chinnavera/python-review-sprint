from bank_models.BankAccount import BankAccount

class SavingsAccount(BankAccount):
    def __init__(self, account_number, owner_name, balance=0.0, interest_rate=0.03):
        super().__init__(account_number, owner_name, balance)
        self.interest_rate = interest_rate

    def apply_interest(self):
        interest = self.balance * self.interest_rate
        return BankAccount.deposit(self, interest)






