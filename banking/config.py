
import mysql.connector
from mysql.connector import Error

DB_CONFIG = {
    "host": "localhost",
    "user": "pybank_user",
    "password": "PyBank@12345",
    "database": "banking_db"
}

MIN_DEPOSIT = 500
MAX_DEPOSIT = 100000
MIN_WITHDRAWAL = 100
MIN_BALANCE = 1000
DAILY_WITHDRAWAL_LIMIT = 50000
MAX_FAILED_ATTEMPTS = 3


def get_connection():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except Error as e:
        print("Database connection error:", e)
        raise
