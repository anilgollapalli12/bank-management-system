from abc import ABC, abstractmethod

from transaction import Transaction, TransactionHistory
from utils.decorators import log_action, validate_amount
from utils.exceptions import InsufficientFundsError


class Account(ABC):
    """Abstract parent: every account type must define withdraw and interest."""

    _next_number = 1000

    def __init__(self, owner_name, balance=0):
        Account._next_number += 1
        self.account_no = Account._next_number
        self.owner_name = owner_name
        self._balance = balance
        self.history = TransactionHistory()

    def _record(self, kind, amount):
        self.history.add(Transaction(kind, amount, self._balance))

    @log_action
    @validate_amount
    def deposit(self, amount):
        self._balance += amount
        self._record("DEPOSIT", amount)

    def get_balance(self):
        return self._balance

    @abstractmethod
    def withdraw(self, amount):
        pass

    @abstractmethod
    def calculate_interest(self):
        pass

    # ---- Magic methods ----
    def __str__(self):
        return (
            f"{self.__class__.__name__} #{self.account_no} | "
            f"{self.owner_name} | Balance: {self._balance:.2f}"
        )

    def __repr__(self):
        return f"{self.__class__.__name__}({self.owner_name!r}, {self._balance})"

    def __eq__(self, other):
        return isinstance(other, Account) and self.account_no == other.account_no

    def __hash__(self):
        return hash(self.account_no)

    def __lt__(self, other):
        return self._balance < other._balance


class SavingsAccount(Account):
    MIN_BALANCE = 500
    INTEREST_RATE = 0.04  # 4% per year

    @log_action
    @validate_amount
    def withdraw(self, amount):
        if self._balance - amount < self.MIN_BALANCE:
            raise InsufficientFundsError(self._balance, amount)
        self._balance -= amount
        self._record("WITHDRAW", amount)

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
        self._record("WITHDRAW", amount)

    def calculate_interest(self):
        return 0