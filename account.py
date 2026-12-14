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