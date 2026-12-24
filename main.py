from bank_models.Bank import Bank
from bank_models.CheckingsAccount import CheckingAccount
from bank_models.SavingsAccount import SavingsAccount

num = 1
bank = Bank("Royal Bank")

while True:
    choice = input("Type 'savings', 'checking', 'transfer', or 'exit': ").lower()

    if choice == "exit":
        break

    elif choice == "savings":
        user = SavingsAccount(account_number=str(num), owner_name=input("Name: "))
        bank.add_account(user)
        print(f"Account number: {num}")
        num += 1

        action = input("Type 'deposit', 'withdraw', or 'interest': ").lower()
        if action == "deposit":
            user.deposit(int(input("Amount: ")))
        elif action == "withdraw":
            user.withdraw(int(input("Amount: ")))
        elif action == "interest":
            user.apply_interest()
        print(f"Balance: {user.balance}")

    elif choice == "checking":
        user = CheckingAccount(account_number=str(num), owner_name=input("Name: "))
        bank.add_account(user)
        print(f"Account number: {num}")
        num += 1

        action = input("Type 'deposit' or 'withdraw': ").lower()
        if action == "deposit":
            user.deposit(int(input("Amount: ")))
        elif action == "withdraw":
            user.withdraw(int(input("Amount: ")))
        print(f"Balance: {user.balance}")

    elif choice == "transfer":
        from_acc = input("From account #: ")
        to_acc = input("To account #: ")
        amount = int(input("Amount: "))
        print("Success!" if bank.transfer(from_acc, to_acc, amount) else "Failed.")

    else:
        print("Invalid input, try again.")
