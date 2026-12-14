from getpass import getpass

from services.bank import Bank
from utils.exceptions import BankError


def create_account(bank):
    name = input("Full name: ").strip()
    kind = input("Account type (savings/current): ").strip()
    pin = getpass("Choose a 4-digit PIN: ").strip()
    deposit = float(input("Opening deposit: "))
    account = bank.open_account(name, pin, kind, deposit)
    print(f"Account created! Your account number is {account.account_no}")


def account_session(bank):
    while bank.current_account is not None:
        print("\n1. Deposit  2. Withdraw  3. Transfer  4. Balance")
        print("5. Statement  6. Add monthly interest  7. Logout")
        choice = input("> ").strip()
        try:
            if choice == "1":
                bank.deposit(float(input("Amount: ")))
                print("Deposited.")
            elif choice == "2":
                bank.withdraw(float(input("Amount: ")))
                print("Withdrawn.")
            elif choice == "3":
                target = int(input("Receiver account number: "))
                bank.transfer(target, float(input("Amount: ")))
                print("Transfer complete.")
            elif choice == "4":
                print(bank.current_account)
            elif choice == "5":
                lines = list(bank.statement())
                print("\n".join(lines) if lines else "No transactions yet.")
            elif choice == "6":
                interest = bank.apply_interest()
                print(f"Interest added: {interest:.2f}")
            elif choice == "7":
                bank.logout()
                print("Logged out.")
            else:
                print("Invalid choice.")
        except BankError as error:
            print(f"Error: {error}")
        except ValueError:
            print("Please enter numbers only.")


def login(bank):
    account_no = int(input("Account number: "))
    pin = getpass("PIN: ").strip()
    account = bank.login(account_no, pin)
    print(f"Welcome, {account.owner_name}!")
    account_session(bank)


def main():
    bank = Bank()
    while True:
        print("\n=== BANK MANAGEMENT SYSTEM ===")
        print("1. Create account  2. Login  3. Exit")
        choice = input("> ").strip()
        try:
            if choice == "1":
                create_account(bank)
            elif choice == "2":
                login(bank)
            elif choice == "3":
                print("Goodbye!")
                break
            else:
                print("Invalid choice.")
        except BankError as error:
            print(f"Error: {error}")
        except ValueError:
            print("Please enter numbers only.")


if __name__ == "__main__":
    main()