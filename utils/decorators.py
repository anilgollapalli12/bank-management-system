import functools
import logging

from utils.exceptions import BankError, InvalidAmountError, NotLoggedInError

logging.basicConfig(
    filename="audit.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
)


def log_action(func):
    """Writes every action, and any failure, to audit.log."""
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        logging.info(f"{func.__name__} on {self.owner_name}: {args}")
        try:
            return func(self, *args, **kwargs)
        except BankError as error:
            logging.warning(f"{func.__name__} FAILED: {error}")
            raise
    return wrapper


def validate_amount(func):
    """Rejects zero, negative or non-numeric amounts."""
    @functools.wraps(func)
    def wrapper(self, amount, *args, **kwargs):
        if not isinstance(amount, (int, float)) or amount <= 0:
            raise InvalidAmountError("Amount must be a positive number")
        return func(self, amount, *args, **kwargs)
    return wrapper


def require_login(func):
    """Blocks a Bank method unless someone is logged in."""
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        if self.current_account is None:
            raise NotLoggedInError("Please log in first")
        return func(self, *args, **kwargs)
    return wrapper