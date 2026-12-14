from account import SavingsAccount, CurrentAccount

savings = SavingsAccount("Anil", 2000)
current = CurrentAccount("Ravi", 1000)

savings.deposit(500)
savings.withdraw(1000)
print("Savings balance:", savings.get_balance())      # 1500

current.withdraw(3000)                                # goes negative, allowed
print("Current balance:", current.get_balance())      # -2000

# Polymorphism: same call, different behavior
for acc in [savings, current]:
    print(acc.owner_name, "interest:", acc.calculate_interest())

# Test the rules
try:
    savings.withdraw(5000)
except ValueError as e:
    print("Error:", e)