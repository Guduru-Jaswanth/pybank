
import re
from decimal import Decimal, InvalidOperation


def validate_name(name):
    if not name or not name.strip():
        raise ValueError("Name cannot be empty.")

    if not re.fullmatch(r"[A-Za-z ]+", name.strip()):
        raise ValueError("Name must contain only letters and spaces.")

    return name.strip()


def validate_pin(pin):
    if not re.fullmatch(r"\d{4}", pin):
        raise ValueError("PIN must contain exactly 4 digits.")

    return pin


def validate_account_type(account_type):
    account_type = account_type.strip().upper()

    if account_type not in ("SAVINGS", "CURRENT"):
        raise ValueError("Account type must be SAVINGS or CURRENT.")

    return account_type


def validate_amount(amount):
    try:
        amount = Decimal(str(amount))
    except (InvalidOperation, ValueError):
        raise ValueError("Please enter a valid amount.")

    if not amount.is_finite() or amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    return amount
