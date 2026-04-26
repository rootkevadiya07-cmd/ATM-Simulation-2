"""Account login and account information functions."""

from database import find_account


def login():
    """Ask for account number and PIN, then return the account."""
    print("\nLogin")
    account_number = input("Enter account number: ").strip()
    pin = input("Enter PIN: ").strip()

    account = find_account(account_number)

    if account is None:
        print("Account not found.")
        return None

    if account["pin"] != pin:
        print("Wrong PIN.")
        return None

    print(f"\nWelcome, {account['name']}!")
    return account


def show_balance(account):
    """Show current balance."""
    print(f"\nYour current balance is Rs. {account['balance']}")


def show_history(account):
    """Show all previous transactions."""
    print("\nTransaction History")

    if not account["history"]:
        print("No transactions yet.")
        return

    for item in account["history"]:
        print(f"- {item}")
