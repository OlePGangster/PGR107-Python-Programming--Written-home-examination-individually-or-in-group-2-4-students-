from bank_account import BankAccount
from menu import Menu

def main():
    menu = Menu()  # Create the menu
    account = None  # Start with no account

    while True:
        choice = menu.get_input()

        if choice == 1:
            if account is None:
                account = BankAccount()
                print("New account opened.")
            else:
                print("Account already exists.")

        elif choice == 2:
            if account:
                try:
                    amount = float(input("Enter amount to deposit: "))
                    account.deposit(amount)
                except ValueError:
                    print("Invalid input. Please enter a number.")
            else:
                print("No account exists. Please open one first.")

        elif choice == 3:
            if account:
                try:
                    amount = float(input("Enter amount to withdraw: "))
                    account.withdraw(amount)
                except ValueError:
                    print("Invalid input. Please enter a number.")
            else:
                print("No account exists. Please open one first.")

        elif choice == 4:
            if account:
                account.add_interest()
            else:
                print("No account exists. Please open one first.")

        elif choice == 5:
            if account:
                print(f"Current balance: ${account.get_balance():.2f}")
            else:
                print("No account exists. Please open one first.")

        elif choice == 6:
            print("Goodbye!")
            break

        else:
            print("Invalid option. Try again.")

main()