class BankAccount:
    def __init__(self, account_holder, account_number, balance):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance

    def display_details(self):
        print("\n----- Account Details -----")
        print("Account Holder:", self.account_holder)
        print("Account Number:", self.account_number)
        print("Balance:", self.balance)

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Amount deposited successfully!")
            print("Updated Balance:", self.balance)
        else:
            print("Invalid deposit amount!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount!")
        elif amount <= self.balance:
            self.balance -= amount
            print("Withdrawal successful!")
            print("Updated Balance:", self.balance)
        else:
            print("Insufficient balance!")


account1 = BankAccount("Komal", 1001, 5000)

account1 = BankAccount("Komal", 1001, 5000)

account1.display_details()
account1.deposit(2000)
account1.withdraw(1000)
account1.display_details()
account1.transaction_history()
