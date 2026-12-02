
from banking.config import get_connection


def check_balance(account_no):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        conn.start_transaction()

        cursor.execute("""
            SELECT balance, account_type, status
            FROM accounts
            WHERE account_no = %s
            FOR UPDATE
        """, (account_no,))

        account = cursor.fetchone()

        if account is None:
            raise ValueError("Account not found")

        balance, account_type, status = account

        if status != "ACTIVE":
            raise ValueError("Account is not active")

        cursor.execute("""
            INSERT INTO transactions
            (account_no, txn_type, amount, balance_after, description)
            VALUES (%s, 'BALANCE_CHECK', NULL, %s, %s)
        """, (
            account_no,
            balance,
            "Balance enquiry"
        ))

        conn.commit()

        return {
            "account_no": account_no,
            "balance": balance,
            "account_type": account_type,
            "status": status
        }

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()
