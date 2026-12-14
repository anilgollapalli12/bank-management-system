from account import Account, SavingsAccount, CurrentAccount
from utils.exceptions import BankError

savings = SavingsAccount("Anil", 2000)
current = CurrentAccount("Ravi", 1000)

savings.deposit(500)
savings.withdraw(1000)
current.withdraw(3000)
print("Savings balance:", savings.get_balance())
print("Current balance:", current.get_balance())

# Polymorphism
for acc in [savings, current]:
    print(acc.owner_name, "interest:", acc.calculate_interest())

# Custom exceptions
try:
    savings.deposit(-100)
except BankError as e:
    print("Error:", e)

try:
    savings.withdraw(5000)
except BankError as e:
    print("Error:", e)

# Abstraction: a plain Account cannot be created
try:
    Account("Test")
except TypeError:
    print("Error: cannot create a plain Account, use Savings or Current")