"""Deposit and withdrawal functions for the ATM project."""


def deposit(account, amount):
    """Add money to the account."""
    if amount <= 0:
        print("\nAmount must be greater than zero.")
        return

    account["balance"] += amount
    account["history"].append(f"Deposited Rs. {amount}")
    print(f"\nRs. {amount} deposited successfully.")


def withdraw(account, amount):
    """Remove money from the account if balance is enough."""
    if amount <= 0:
        print("\nAmount must be greater than zero.")
        return

    if amount > account["balance"]:
        print("\nNot enough balance.")
        return

    account["balance"] -= amount
    account["history"].append(f"Withdrew Rs. {amount}")
    print(f"\nRs. {amount} withdrawn successfully.")
