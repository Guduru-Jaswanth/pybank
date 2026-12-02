
from banking.config import get_connection


def get_transaction_history(account_no, limit=10, txn_type=None,
                            start_date=None, end_date=None):

    if not isinstance(limit, int) or isinstance(limit, bool) or limit < 1:
        raise ValueError("Limit must be a positive integer")

    if txn_type and txn_type not in [
        "DEPOSIT", "WITHDRAWAL", "BALANCE_CHECK"
    ]:
        raise ValueError("Invalid transaction type")

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        query = """
            SELECT txn_id, txn_type, amount,
                   balance_after, description, txn_date
            FROM transactions
            WHERE account_no = %s
        """

        values = [account_no]

        if txn_type:
            query += " AND txn_type = %s"
            values.append(txn_type)

        if start_date:
            query += " AND txn_date >= %s"
            values.append(start_date)

        if end_date:
            query += " AND txn_date < DATE_ADD(%s, INTERVAL 1 DAY)"
            values.append(end_date)

        query += " ORDER BY txn_date DESC LIMIT %s"
        values.append(limit)

        cursor.execute(query, tuple(values))

        return cursor.fetchall()

    finally:
        cursor.close()
        conn.close()


def get_account_summary(account_no):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                COUNT(CASE WHEN txn_type = 'DEPOSIT' THEN 1 END)
                    AS deposit_count,
                COUNT(CASE WHEN txn_type = 'WITHDRAWAL' THEN 1 END)
                    AS withdrawal_count,
                COALESCE(SUM(CASE WHEN txn_type = 'DEPOSIT'
                    THEN amount ELSE 0 END), 0) AS total_deposits,
                COALESCE(SUM(CASE WHEN txn_type = 'WITHDRAWAL'
                    THEN amount ELSE 0 END), 0) AS total_withdrawals
            FROM transactions
            WHERE account_no = %s
        """, (account_no,))

        return cursor.fetchone()

    finally:
        cursor.close()
        conn.close()
