from abc import ABC, abstractmethod

class Account(ABC):
    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    @abstractmethod
    def display_info(self):
        pass


class BankAccount(Account):

    bank_name = "National Bank of Egypt"
    total_accounts = 0
    def __init__(self,account_number,owner_name,balance):
        if not BankAccount.validate_account_number(account_number):
                raise ValueError("Account number must be exactly 10 digits")
        self.account_number=account_number
        self.owner_name=owner_name
        self.balance=balance
        BankAccount.total_accounts+=1

    def display_info(self):
        print(f"Account Number: {self.account_number}")
        print(f"Owner Name: {self.owner_name}")
        print(f"Balance: {self.balance}")


    @property
    def balance(self):
            return self._balance

    @balance.setter
    def balance(self,value):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Balance is not number ")
        if value<0:
            raise ValueError ("Balance is Negative ")
        self._balance=value


    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero")
        self._balance += amount
        print(f"Deposit successful: {amount} added. New balance: {self._balance}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount
        print(f"Withdrawal successful: {amount} withdrawn. New balance: {self._balance}")


    @classmethod
    def get_total_accounts(cls):
        return cls.total_accounts

    @classmethod
    def change_bank_name(cls,new_name):
        cls.bank_name=new_name

    @staticmethod
    def validate_account_number(account_number):
        if not isinstance(account_number, str):
            return False
        if len(account_number) != 10 or not account_number.isdigit():
            return False
        return True


acc1 = BankAccount("1234567890", "Ahmed Ali", 5000)
acc2 = BankAccount("2345678901", "Sara Hassan", 12000)
acc3 = BankAccount("3456789012", "Omar Khaled", 800)

acc1.display_info()

print("Depositing 1000 EGP...")
try:
    acc1.deposit(1000)
except ValueError as e:
    print(f"Deposit failed: {e}")
print(f"Current Balance: {acc1.balance} EGP")

print("Withdrawing 1500 EGP...")
try:
    acc1.withdraw(1500)
except ValueError as e:
    print(f"Withdrawal failed: {e}")
print(f"Current Balance: {acc1.balance} EGP")

print("Withdrawing 7000 EGP...")
try:
    acc1.withdraw(7000)
except ValueError as e:
    print(f"Withdrawal failed: {e}")
print(f"Current Balance: {acc1.balance} EGP")

print(f"Total Accounts: {BankAccount.get_total_accounts()}")

