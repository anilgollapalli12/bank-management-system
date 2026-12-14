class Account:
    def __init__(self, owner_name, balance=0):
        self.owner_name = owner_name
        self._balance = balance

    def deposit(self, amount):
        self._balance = self._balance + amount

    def withdraw(self, amount):
        self._balance = self._balance - amount

    def get_balance(self):
        return self._balance


class SavingsAccount(Account):
    MIN_BALANCE = 500
    INTEREST_RATE = 0.04  # 4% per year

    def withdraw(self, amount):
        if self._balance - amount < self.MIN_BALANCE:
            raise ValueError("Insufficient funds: minimum balance of 500 required")
        super().withdraw(amount)

    def calculate_interest(self):
        return self._balance * self.INTEREST_RATE / 12


class CurrentAccount(Account):
    OVERDRAFT_LIMIT = 5000

    def withdraw(self, amount):
        if self._balance + self.OVERDRAFT_LIMIT < amount:
            raise ValueError("Overdraft limit exceeded")
        super().withdraw(amount)

    def calculate_interest(self):
        return 0