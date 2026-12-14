from account import CurrentAccount, SavingsAccount
from transaction import statement_lines
from utils.decorators import require_login
from utils.exceptions import AccountNotFoundError, BankError
from utils.validators import validate_name, validate_pin_format


class Bank:
    """Manages all accounts and the currently logged-in session."""

    ACCOUNT_TYPES = {"savings": SavingsAccount, "current": CurrentAccount}

    def __init__(self):
        self._accounts = {}
        self.current_account = None

    def _find(self, account_no):
        account = self._accounts.get(account_no)
        if account is None:
            raise AccountNotFoundError(f"Account {account_no} not found")
        return account

    def open_account(self, name, pin, kind, opening_deposit=0):
        validate_name(name)
        validate_pin_format(pin)
        account_class = self.ACCOUNT_TYPES.get(kind.lower())
        if account_class is None:
            raise BankError("Account type must be 'savings' or 'current'")

        account = account_class(name.strip(), pin)
        if opening_deposit != 0:
            account.deposit(opening_deposit)
        self._accounts[account.account_no] = account
        return account

    def login(self, account_no, pin):
        account = self._find(account_no)
        account.verify_pin(pin)
        self.current_account = account
        return account

    def logout(self):
        self.current_account = None

    @require_login
    def deposit(self, amount):
        self.current_account.deposit(amount)

    @require_login
    def withdraw(self, amount):
        self.current_account.withdraw(amount)

    @require_login
    def transfer(self, to_account_no, amount):
        target = self._find(to_account_no)
        if target == self.current_account:
            raise BankError("Cannot transfer to the same account")
        self.current_account.withdraw(amount)
        try:
            target.deposit(amount)
        except BankError:
            self.current_account.deposit(amount)  # roll back
            raise

    @require_login
    def statement(self, kind=None):
        return statement_lines(self.current_account.history, kind)

    @require_login
    def apply_interest(self):
        interest = self.current_account.calculate_interest()  # polymorphism
        if interest > 0:
            self.current_account.deposit(interest)
        return interest