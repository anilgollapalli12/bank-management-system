from account import SavingsAccount, CurrentAccount
from transaction import statement_lines

savings = SavingsAccount("Anil", 2000)
current = CurrentAccount("Ravi", 1000)

savings.deposit(500)
savings.withdraw(1000)
savings.deposit(250)
current.withdraw(3000)

# __str__ and __repr__
print(savings)
print(repr(current))

# __len__
print("Transactions in savings:", len(savings.history))

# Iterator: loop directly over the history
print("\nFull history:")
for transaction in savings.history:
    print(transaction)

# Generator: only deposits
print("\nDeposits only:")
for line in statement_lines(savings.history, "DEPOSIT"):
    print(line)

# __eq__ and __lt__
print("\nSame account?", savings == current)
print("Sorted by balance:", [a.owner_name for a in sorted([savings, current])])