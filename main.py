from account import Account

acc = Account("Anil", 1000)
acc.deposit(500)
acc.withdraw(200)
print(acc.get_balance())