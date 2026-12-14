from abc import ABC, abstractmethod

from utils.decorators import log_action, validate_amount
from utils.exceptions import InsufficientFundsError


class Account(ABC):
    """Abstract parent: every account type must define withdraw and interest."""

    def __init__(self, owner_name, balance=0):
        self.owner_name = owner_name
        self._balance = balance

    @log_action
    @validate_amount
    def deposit(self, amount):
        self._balance += amount

    def get_balance(self):
        return self._balance

    @abstractmethod
    def withdraw(self, amount):
        pass

    @abstractmethod
    def calculate_interest(self):
        pass


class SavingsAccount(Account):
    MIN_BALANCE = 500
    INTEREST_RATE = 0.04  # 4% per year

    @log_action
    @validate_amount
    def withdraw(self, amount):
        if self._balance - amount < self.MIN_BALANCE:
            raise InsufficientFundsError(self._balance, amount)
        self._balance -= amount

    def calculate_interest(self):
        return self._balance * self.INTEREST_RATE / 12


class CurrentAccount(Account):
    OVERDRAFT_LIMIT = 5000

    @log_action
    @validate_amount
    def withdraw(self, amount):
        if self._balance + self.OVERDRAFT_LIMIT < amount:
            raise InsufficientFundsError(self._balance, amount)
        self._balance -= amount

    def calculate_interest(self):
        return 0