from utils.exceptions import BankError, InvalidPINError


def validate_pin_format(pin):
    if not (pin.isdigit() and len(pin) == 4):
        raise InvalidPINError("PIN must be exactly 4 digits")


def validate_name(name):
    if not name.strip():
        raise BankError("Name cannot be empty")