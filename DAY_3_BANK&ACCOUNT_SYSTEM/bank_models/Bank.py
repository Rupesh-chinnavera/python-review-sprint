
class Bank:
    def __init__(self, name):
        self.accounts = {}
        self.name = name
    def add_account(self, account):
        if account.account_number not in self.accounts:
            self.accounts[account.account_number] = account
            return True
        else:
            return False
    def look_account(self, account_number):
        if account_number in self.accounts:
            return self.accounts[account_number]
        else:
            return None
    def transfer(self, from_acc, to_acc, amount):
        a1 = self.look_account(from_acc)
        a2 = self.look_account(to_acc)

        if a1 is not None and a2 is not None:
            if from_acc == to_acc:
                return False
            elif a1.withdraw(amount):
                a2.deposit(amount)
                return True
        return False
