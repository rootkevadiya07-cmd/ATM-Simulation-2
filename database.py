"""Simple in-memory database for the ATM project.

This file stores sample accounts in a dictionary. In a real project, this
would be replaced with a database such as SQLite or MySQL.
"""


accounts = {
    "1001": {
        "name": "Hitva",
        "pin": "1234",
        "balance": 5000,
        "history": [],
    },
    "1002": {
        "name": "Guest",
        "pin": "0000",
        "balance": 2500,
        "history": [],
    },
}


def find_account(account_number):
    """Return account details if the account number exists."""
    return accounts.get(account_number)
