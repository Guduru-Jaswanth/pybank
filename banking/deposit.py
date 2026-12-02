
from decimal import Decimal, InvalidOperation
from datetime import datetime
from banking.config import get_connection, MIN_DEPOSIT, MAX_DEPOSIT


def deposit_money(account_no, amount):

    try:
        amount = Decimal(str(amount))
    except (InvalidOperation, ValueError):
        raise ValueError("Please enter a valid deposit amount")

    if not amount.is_finite() or amount <= 0:
        raise ValueError("Invalid deposit amount")

    if amount < MIN_DEPOSIT:
        raise ValueError(f"Minimum deposit is Rs.{MIN_DEPOSIT}")

    if amount > MAX_DEPOSIT:
        raise ValueError(f"Maximum deposit is Rs.{MAX_DEPOSIT}")

    conn = get_connection()
    cursor = conn.cursor()

    try:
        conn.start_transaction()

        cursor.execute("""
            SELECT balance, status
            FROM accounts
            WHERE account_no = %s
            FOR UPDATE
        """, (account_no,))

        account = cursor.fetchone()

        if account is None:
            raise ValueError("Account not found")

        if account[1] != "ACTIVE":
            raise ValueError("Account is not active")

        new_balance = Decimal(str(account[0])) + amount

        cursor.execute("""
            UPDATE accounts
            SET balance = %s
            WHERE account_no = %s
        """, (new_balance, account_no))

        cursor.execute("""
            INSERT INTO transactions
            (account_no, txn_type, amount, balance_after, description)
            VALUES (%s, 'DEPOSIT', %s, %s, %s)
        """, (
            account_no,
            amount,
            new_balance,
            "Cash deposit"
        ))

        transaction_id = cursor.lastrowid
        transaction_date = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        conn.commit()

        return {
            "account_no": account_no,
            "transaction_id": transaction_id,
            "transaction_type": "DEPOSIT",
            "amount": amount,
            "balance": new_balance,
            "date": transaction_date
        }

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()
