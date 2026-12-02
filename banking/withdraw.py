
from decimal import Decimal, InvalidOperation
from datetime import datetime

from banking.config import (
    get_connection,
    MIN_WITHDRAWAL,
    MIN_BALANCE,
    DAILY_WITHDRAWAL_LIMIT
)


def withdraw_money(account_no, amount):

    try:
        amount = Decimal(str(amount))
    except (InvalidOperation, ValueError):
        raise ValueError("Invalid withdrawal amount")

    if not amount.is_finite() or amount <= 0:
        raise ValueError("Invalid withdrawal amount")

    if amount < MIN_WITHDRAWAL:
        raise ValueError(
            f"Minimum withdrawal is Rs.{MIN_WITHDRAWAL}"
        )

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

        current_balance = Decimal(str(account[0]))

        if current_balance - amount < MIN_BALANCE:
            raise ValueError("Minimum balance of Rs.1000 must be maintained")

        cursor.execute("""
            SELECT total_withdrawn
            FROM daily_withdrawal_limits
            WHERE account_no = %s
            AND limit_date = CURDATE()
            FOR UPDATE
        """, (account_no,))

        daily_record = cursor.fetchone()

        already_withdrawn = (
            Decimal(str(daily_record[0]))
            if daily_record else Decimal("0")
        )

        if already_withdrawn + amount > DAILY_WITHDRAWAL_LIMIT:
            raise ValueError("Daily withdrawal limit exceeded")

        new_balance = current_balance - amount
        new_daily_total = already_withdrawn + amount

        cursor.execute("""
            UPDATE accounts
            SET balance = %s
            WHERE account_no = %s
        """, (new_balance, account_no))

        cursor.execute("""
            INSERT INTO daily_withdrawal_limits
            (account_no, limit_date, total_withdrawn)
            VALUES (%s, CURDATE(), %s)
            ON DUPLICATE KEY UPDATE
            total_withdrawn = %s
        """, (
            account_no,
            new_daily_total,
            new_daily_total
        ))

        cursor.execute("""
            INSERT INTO transactions
            (account_no, txn_type, amount, balance_after, description)
            VALUES (%s, 'WITHDRAWAL', %s, %s, %s)
        """, (
            account_no,
            amount,
            new_balance,
            "Cash withdrawal"
        ))

        transaction_id = cursor.lastrowid
        transaction_date = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        conn.commit()

        return {
            "account_no": account_no,
            "transaction_id": transaction_id,
            "transaction_type": "WITHDRAWAL",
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
