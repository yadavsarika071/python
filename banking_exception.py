
# Exception Handling in Banking Application

class InsufficientBalanceError(Exception):
    pass


class BankAccount:

    def __init__(self, balance):
        self.balance = balance

    # Deposit money
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero")

        self.balance += amount
        print("Amount deposited successfully!")

    # Withdraw money
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero")

        if amount > self.balance:
            raise InsufficientBalanceError(
                "Insufficient balance!"
            )

        self.balance -= amount
        print("Amount withdrawn successfully!")

    # Check balance
    def check_balance(self):
        print("Current Balance:", self.balance)


# Main Program
account = BankAccount(5000)

while True:
    print("\n--- Banking Application ---")
    print("1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Check Balance")
    print("4. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            amount = float(input("Enter deposit amount: "))
            account.deposit(amount)

        elif choice == 2:
            amount = float(input("Enter withdrawal amount: "))
            account.withdraw(amount)

        elif choice == 3:
            account.check_balance()

        elif choice == 4:
            print("Thank you for using our banking system!")
            break

        else:
            print("Invalid choice!")

    except ValueError as e:
        print("Invalid Input:", e)

    except InsufficientBalanceError as e:
        print("Transaction Failed:", e)

    finally:
        print("Transaction process completed.")
