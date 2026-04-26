
from account import login, show_balance, show_history
from utils import menu
from transactions import deposit, withdraw


def get_amount(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        print("\nPlease enter a valid number.")
        return None


print("Welcome to ATM Project")

account = login()

if account:
    while True:
        menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            show_balance(account)

        elif choice == "2":
            amount = get_amount("Enter amount to deposit: ")
            if amount is not None:
                deposit(account, amount)

        elif choice == "3":
            amount = get_amount("Enter amount to withdraw: ")
            if amount is not None:
                withdraw(account, amount)

        elif choice == "4":
            show_history(account)

        elif choice == "5":
            print("Thank You")
            break

        else:
            print("\nInvalid choice. Please enter a number from 1 to 5.")

else:
    print("Login Failed")
