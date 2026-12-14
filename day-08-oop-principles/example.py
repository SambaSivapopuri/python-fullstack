from abc import ABC, abstractmethod


class Account(ABC):                      # abstraction
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance         # encapsulation

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.__balance += amount

    @abstractmethod
    def account_type(self):
        ...


class SavingsAccount(Account):           # inheritance
    def account_type(self):              # polymorphism
        return "Savings"


class SalaryAccount(Account):
    def account_type(self):
        return "Salary"


for account in [SavingsAccount("Asha", 500), SalaryAccount("Ravi")]:
    account.deposit(100)
    print(account.owner, account.account_type(), account.balance)
