# Bank Management System (OOP and Advanced Python)

A secure, menu-driven banking application built with object-oriented and
advanced Python concepts. This project grew out of an earlier dictionary-based
console banking mini project, redesigned from scratch with OOP.

## Features
- Create Savings and Current accounts
- Deposit, withdraw, transfer, balance, statement, monthly interest
- Salted PIN hashing (PBKDF2), lockout after 3 wrong PINs
- Audit log of every transaction and failed attempt

## How to run
    python main.py

## How to test
    pip install pytest
    python -m pytest -v

## Project structure
    bank-management-system/
    ├── main.py              # menu-driven program
    ├── account.py           # Account (abstract), SavingsAccount, CurrentAccount
    ├── transaction.py       # Transaction, TransactionHistory, statement generator
    ├── services/bank.py     # Bank: manages accounts and login session
    ├── utils/               # exceptions, decorators, security, validators
    └── tests/test_bank.py   # pytest unit tests

## Concept mapping
| Concept | Where |
|---|---|
| Classes and objects | `Account`, `Transaction`, `Bank` |
| Inheritance | `SavingsAccount` and `CurrentAccount` extend `Account` (account.py) |
| Polymorphism | `withdraw()` and `calculate_interest()` differ per account type |
| Abstraction | `Account(ABC)` with `@abstractmethod` (account.py) |
| Encapsulation | `_balance`, hashed PIN, `verify_pin()` (account.py) |
| Magic methods | `__str__`, `__repr__`, `__eq__`, `__hash__`, `__lt__`, `__len__`, `__iter__`, `__next__` |
| Decorators | `@log_action`, `@validate_amount`, `@require_login` (utils/decorators.py) |
| Iterator | `TransactionHistory` (transaction.py) |
| Generator | `statement_lines()` using `yield` (transaction.py) |
| Modules and packages | `utils/`, `services/` |
| Exception handling | Custom exceptions (utils/exceptions.py), try/except in main.py |
| Clean code | Docstrings, type hints, PEP 8, unit tests |

## Security notes
- PINs are never stored, only a salted PBKDF2-SHA256 hash.
- The audit log records account numbers and actions, never PINs.

## Author
Anil Gollapalli, Vignan's Institute of Information Technology