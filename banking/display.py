
from decimal import Decimal


def display_account_details(account):
    print("\n========== ACCOUNT DETAILS ==========")
    print("Account Number:", account.get("account_no"))
    print("Account Holder:", account.get("holder_name"))
    print("Account Type:", account.get("account_type"))
    print("Balance: ₹", account.get("balance"))
    print("Status:", account.get("status"))


def display_transaction_history(transactions):
    print("\n========== TRANSACTION HISTORY ==========")

    if not transactions:
        print("No transactions found.")
        return

    for transaction in transactions:
        print("--------------------------------------")
        print("Transaction ID:", transaction.get("transaction_id"))
        print("Type:", transaction.get("txn_type"))
        print("Amount:", transaction.get("amount"))
        print("Date:", transaction.get("created_at"))
        print("Description:", transaction.get("description"))


def display_account_summary(summary):
    print("\n========== ACCOUNT SUMMARY ==========")
    print("Total Transactions:", summary.get("total_transactions", 0))
    print("Total Deposits: ₹", summary.get("total_deposits", Decimal("0.00")))
    print("Total Withdrawals: ₹", summary.get("total_withdrawals", Decimal("0.00")))
