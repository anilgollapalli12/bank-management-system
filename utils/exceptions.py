class BankError(Exception):
    """Base class for all errors in the bank system."""


class InsufficientFundsError(BankError):
    def __init__(self, balance, amount):
        super().__init__(
            f"Insufficient funds: balance {balance}, requested {amount}"
        )


class InvalidAmountError(BankError):
    pass


class InvalidPINError(BankError):
    pass


class AccountLockedError(BankError):
    pass


class AccountNotFoundError(BankError):
    pass


class NotLoggedInError(BankError):
    pass