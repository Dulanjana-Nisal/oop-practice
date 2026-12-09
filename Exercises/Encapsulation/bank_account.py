# Bank Account System
from decimal import Decimal

# class BankAccount:
#     def __init__(self,account_number, owner):
#         self.__account_number = account_number
#         self.__owner = owner
#         self.__balance = 0
#         self.__transaction_history = []

#     @property # read only user account number
#     def account_number(self):
#         return self.__account_number
    
#     @property # read only user account name (owner)
#     def owner(self):
#         if self.__owner is None or self.__owner == "":
#             raise ValueError("Owner should have name")

#         return self.__owner

#     @property # read only user balance
#     def balance(self):
#         if self.__balance < 0:
#             raise ValueError("Balance not should be negative")

#         return self.__balance
    
#     @property # read only user transaction history
#     def transaction_history(self):
#         if len(self.__transaction_history) <= 0:
#             return f"You have not transactions yet"

#         return self.__transaction_history
    
#     def deposit(self, amount):
#         # validations
#         amount = Decimal(str(amount))
#         if amount < 1:
#             raise ValueError("Deposit value should be grater that 0")
        
#         # Deposit proceed
#         self.__balance += amount
#         print("Deposit successfully")

#         # update history
#         self.__transaction_history.append(f"Deposit {amount} of amount")

#     def withdraw(self, amount):
#         # validations
#         amount = Decimal(str(amount))
#         if amount < 0:
#             raise ValueError("Withdraw value should be grater that 0")
        
#         if self.__balance < amount:
#             raise ValueError("You have not enough money on your bank account!")
        
#         # Withdraw proceed
#         self.__balance -= amount
#         print(f"Withdraw Successfully. Your amount is: {amount}")

#         # update history
#         self.__transaction_history.append(f"Withdraw {amount} of amount")

# class Bank:
#     def __init__(self):
#         self.__accounts = {}
#         self.__next_number = 1001

#     def create_account(self, owner):
#         account = BankAccount(self.__next_number, owner)
#         self.__accounts[self.__next_number] = account
#         self.__next_number += 1
#         return account
    
#     def get_account(self, number):
#         account = self.__accounts[number]
#         if account == False:
#             raise ValueError("Account not found")
#         return account

#     def transfer(self, from_number, to_number, amount):
#         if from_number == to_number:
#             raise ValueError("Cant transfer money to your own account")
        
#         sender = self.get_account(from_number)
#         receiver = self.get_account(to_number)

#         # take money from sender
#         sender.withdraw(amount)

#         # give the money to receiver
#         receiver.deposit(amount)


class BankAccount:
    def __init__(self, account_number, owner):
        self.__account_number = account_number
        self.__owner = owner
        self.__balance = 0
        self.__transaction_history = []
    
    @property
    def account_number(self):
        return self.__account_number
    
    @property
    def owner(self):
        return self.__balance
    
    @property
    def balance(self):
        return self.__balance
    
    @property
    def transaction_history(self):
        return tuple(self.transaction_history)
    
    def deposit(self, amount):
        if amount < 0 :
            raise ValueError("Amount should not be negative")
        
        self.__balance += amount
        self.__transaction_history.append(f"Deposit {amount}")
        print("Deposit successfully")

    def withdraw(self, amount):
        if self.__balance < amount:
            raise ValueError("You have not enough money in your bank account")
        
        self.__balance -= amount
        self.__transaction_history.append(f"Withdraw {amount}")
        print("Withdraw Successfully")

class Bank:
    def __init__(self):
        self.__accounts = {}
        self.__next_number = 1001
    
    def create_account(self, name):
        account = BankAccount(self.__next_number, name)
        self.__accounts[self.__next_number] = account
        self.__next_number += 1
        return account
    
    def get_account(self, number):
        user_account = self.__accounts[number]
        if user_account is None:
            raise ValueError("User is not exist")

        return user_account
    
    def transfer(self, from_number, to_number, amount):
        sender = self.get_account(from_number)
        receiver = self.get_account(to_number)

        if sender == receiver:
            raise ValueError("Cant transfer money to own account")

        if sender is None or receiver is None:
            raise ValueError("Cant connect accounts")
        
        sender.withdraw(amount)
        receiver.deposit(amount)


# executions
bank = Bank()
a = bank.create_account("Amal")
b = bank.create_account("Nimal")

a.deposit(1000)
bank.transfer(a.account_number, b.account_number, 300)
assert a.balance == 700 and b.balance == 300

for bad in (lambda: a.withdraw(5000),
            lambda: a.deposit(-10),
            lambda: bank.transfer(a.account_number, 9999, 100)):
    try:
        bad()
        print("FAIL: should have raised ValueError")
    except ValueError as e:
        print("OK:", e)

try:
    a.balance = 999999
    print("FAIL: balance was changed")
except AttributeError:
    print("OK: balance is read-only")

assert a.balance == 700

























