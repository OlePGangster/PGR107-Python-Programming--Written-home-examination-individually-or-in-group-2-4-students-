class Menu:
    def __init__(self):
        # List of all menu options
        self.options = [
            "Open a new account",
            "Deposit money into your account",
            "Withdraw money from your account",
            "Add interests to your account",
            "Get the current balance of your account",
            "Quit"
        ]

    def get_input(self):
        # Prints the menu and retrieves user's choice
        print("\n--- Menu ---")
        for idx, option in enumerate(self.options, start=1):
            print(f"{idx}\t{option}")
        try:
            choice = int(input("Enter your choice: "))
            return choice
        except ValueError:
            print("Please enter a valid number.")
            return -1