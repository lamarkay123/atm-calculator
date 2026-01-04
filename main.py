# Simple ATM 
def deposit(balance, amount):
    return balance + amount
def withdraw(balance, amount):
    return balance - amount
def check_balance(balance):
    return balance
def atm():
    balance = 1000.0

    print("Welcome to the Simple ATM!")
    print("Available commands: deposit, withdraw, balance, exit")
    while True:
        command = input("\nEnter command: ").strip().lower()
        if command == "deposit":
            try:
                amount = float(input("Enter amount to deposit: "))
                if amount <= 0:
                    print("Deposit amount must be positive.")
                else:
                    balance = deposit(balance, amount)
                    print(f"Deposited ${amount:.2f}. New balance: ${balance:.2f}")
            except ValueError:
                print(" Invalid amount. Please enter a number.")
        elif command == "withdraw":
            try:
                amount = float(input("Enter amount to withdraw: "))
                if amount <= 0:
                    print("Withdrawal amount must be positive.")
                elif amount > balance:
                    print(" Insufficient funds.")
                else:
                    balance = withdraw(balance, amount)
                    print(f" Withdrawn ${amount:.2f}. New balance: ${balance:.2f}")
            except ValueError:
                print("Invalid amount. Please enter a number.")
        elif command == "balance":
            print(f"Current balance: ${check_balance(balance):.2f}")
        elif command == "exit":
            print("Thank you for using the ATM. Goodbye!")
            break
        else:
            print("Unknown command. Please use: deposit, withdraw, balance, exit")
if __name__ == "__main__":
    atm()