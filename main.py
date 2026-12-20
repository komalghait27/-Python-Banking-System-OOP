from abc import ABC, abstractmethod
class Account(ABC):

    @abstractmethod
    def account_type(self):
        pass
class BankAccount(Account):
    def __init__(self, account_holder, account_number, balance):
        self.account_holder = account_holder
        self.account_number = account_number
       self.__balance = balance
        self.transactions = []

    def account_type(self):
        print("General Bank Account")
 

def get_balance(self):
        return self.__balance


    def display_details(self):
        print("\n----- Account Details -----")
        print("Account Holder:", self.account_holder)
        print("Account Number:", self.account_number)
        print("Balance:",self.__balance)

    def deposit(self, amount):
        if amount > 0:
           self.__balance += amount
            print("Amount deposited successfully!")
            print("Updated Balance:", self.__balance)
        else:
            print("Invalid deposit amount!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount!")
        elif amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawal successful!")
            print("Updated Balance:",self.__balance)
        else:
            print("Insufficient balance!")

class SavingsAccount(BankAccount):
    def __init__(self, account_holder, account_number, balance, interest_rate):
        super().__init__(account_holder, account_number, balance)
        self.interest_rate = interest_rate

    def display_interest_rate(self):
        print("Interest Rate:", self.interest_rate, "%")

    def account_type(self):
        print("Savings Account")
        
account1 = BankAccount("Komal", 1001, 5000)

account1 = BankAccount("Komal", 1001, 5000)
savings = SavingsAccount("Komal", 1002, 10000, 5)

savings.display_details()
savings.display_interest_rate()
savings.deposit(2000)

account1.display_details()
account1.deposit(2000)
account1.withdraw(1000)
account1.display_details()
account1.transaction_history()
account1.account_type()
savings.account_type()
