class BankAccount:
    def __init__(self):
        # The account balance starts at 0
        self.balance = 0.0

    def deposit(self, amount):
        # Deposits money into the account if the amount is positive
        if amount > 0:
            self.balance += amount
            print(f"${amount:.2f} deposited. New balance: ${self.balance:.2f}")
        else:
            print("Amount must be positive.")

    def withdraw(self, amount):
        # Withdraws money if the balance is sufficient
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"${amount} withdrawn. New balance: ${self.balance:.2f}")
        else:
            print("Insufficient funds or invalid amount.")

    def add_interest(self, rate=0.02):
        # Adds 2% interest to the current balance
        interest = self.balance * rate
        self.balance += interest
        print(f"Interest of {interest:.2f} added. New balance: ${self.balance:.2f}")

    def get_balance(self):
        # Returns the current account balance
        return self.balance