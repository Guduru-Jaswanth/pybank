
import hashlib
import secrets
import hmac
from decimal import Decimal, InvalidOperation

from banking.config import get_connection, MIN_BALANCE


def generate_account_number():

    conn = get_connection()
    cursor = conn.cursor()

    try:
        while True:
            account_no = "ACC" + str(
                secrets.randbelow(900000000) + 100000000
            )

            cursor.execute(
                "SELECT account_no FROM accounts WHERE account_no = %s",
                (account_no,)
            )

            if cursor.fetchone() is None:
                break

        return account_no

    finally:
        cursor.close()
        conn.close()


def hash_pin(pin):
    return hashlib.sha256(pin.encode()).hexdigest()


def create_account(holder_name, pin, account_type, opening_deposit):

    if not holder_name.strip():
        raise ValueError("Account holder name cannot be empty")

    if not pin.isdigit() or len(pin) != 4:
        raise ValueError("PIN must contain exactly 4 digits")

    account_type = account_type.upper()

    if account_type not in ["SAVINGS", "CURRENT"]:
        raise ValueError("Invalid account type")

    try:
        amount = Decimal(str(opening_deposit))
    except (InvalidOperation, ValueError):
        raise ValueError("Invalid opening deposit")

    if not amount.is_finite() or amount < MIN_BALANCE:
        raise ValueError(
            f"Opening deposit must be at least Rs.{MIN_BALANCE}"
        )

    account_no = generate_account_number()
    pin_hash = hash_pin(pin)

    conn = get_connection()
    cursor = conn.cursor()

    try:
        conn.start_transaction()

        cursor.execute("""
            INSERT INTO accounts
            (account_no, holder_name, pin_hash, balance, account_type)
            VALUES (%s, %s, %s, %s, %s)
        """, (
            account_no,
            holder_name.strip(),
            pin_hash,
            amount,
            account_type
        ))

        cursor.execute("""
            INSERT INTO transactions
            (account_no, txn_type, amount, balance_after, description)
            VALUES (%s, 'DEPOSIT', %s, %s, %s)
        """, (
            account_no,
            amount,
            amount,
            "Opening deposit"
        ))

        cursor.execute("""
            INSERT INTO audit_log
            (account_no, event_type, details)
            VALUES (%s, %s, %s)
        """, (
            account_no,
            "ACCOUNT_CREATED",
            "New bank account created"
        ))

        conn.commit()

        return account_no

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()


def authenticate_account(account_no, pin):

    if not pin.isdigit() or len(pin) != 4:
        raise ValueError("PIN must contain exactly 4 digits")

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT * FROM accounts
            WHERE account_no = %s
            FOR UPDATE
        """, (account_no,))

        account = cursor.fetchone()

        if account is None:
            raise ValueError("Account not found")

        if account["status"] == "LOCKED":
            raise ValueError("Your account is locked")

        if account["status"] != "ACTIVE":
            raise ValueError("Account is inactive")

        entered_hash = hash_pin(pin)

        if not hmac.compare_digest(
            entered_hash,
            account["pin_hash"]
        ):

            attempts = account["failed_attempts"] + 1

            if attempts >= 3:

                cursor.execute("""
                    UPDATE accounts
                    SET failed_attempts = %s,
                        status = 'LOCKED'
                    WHERE account_no = %s
                """, (attempts, account_no))

                event = "ACCOUNT_LOCKED"
                message = "Account locked after 3 incorrect PIN attempts"

            else:

                cursor.execute("""
                    UPDATE accounts
                    SET failed_attempts = %s
                    WHERE account_no = %s
                """, (attempts, account_no))

                event = "LOGIN_FAILED"
                message = "Incorrect PIN. Attempts: " + str(attempts)

            cursor.execute("""
                INSERT INTO audit_log
                (account_no, event_type, details)
                VALUES (%s, %s, %s)
            """, (account_no, event, message))

            conn.commit()

            raise ValueError(message)

        cursor.execute("""
            UPDATE accounts
            SET failed_attempts = 0
            WHERE account_no = %s
        """, (account_no,))

        cursor.execute("""
            INSERT INTO audit_log
            (account_no, event_type, details)
            VALUES (%s, %s, %s)
        """, (
            account_no,
            "LOGIN_SUCCESS",
            "Customer logged in successfully"
        ))

        conn.commit()

        return account

    except Exception:
        if conn.in_transaction:
            conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()
