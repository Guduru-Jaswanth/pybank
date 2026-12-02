# PyBank – Banking Management System

## Project Overview

PyBank is a console-based Banking Management System developed using Python and MySQL. It provides essential banking operations such as account creation, customer authentication, deposits, withdrawals, balance enquiries, and transaction history.

The application uses MySQL to store customer account information and transaction records securely and consistently.

## Technologies Used

- **Programming Language:** Python
- **Database:** MySQL 8
- **Database Connector:** MySQL Connector/Python
- **IDE:** Visual Studio Code
- **Concepts:** Object-Oriented Programming, Exception Handling, SQL Transactions, Input Validation

## Key Features

1. **Account Creation**
   - Create savings and current accounts.
   - Generate unique account numbers.
   - Store PINs as SHA-256 hashes.

2. **Customer Authentication**
   - Login using account number and PIN.
   - Track failed login attempts.
   - Lock accounts after three failed attempts.

3. **Deposit**
   - Deposit money into an account.
   - Enforce minimum and maximum deposit limits.
   - Update account balance and transaction records.

4. **Withdrawal**
   - Withdraw money from an account.
   - Check minimum balance requirements.
   - Enforce daily withdrawal limits.

5. **Balance Enquiry**
   - View the current account balance.
   - Record balance enquiries.

6. **Transaction History**
   - View previous deposits and withdrawals.
   - Filter transactions using available criteria.

7. **Account Summary**
   - View total deposits.
   - View total withdrawals.
   - View transaction statistics.

## Project Structure

```text
PyBank/
│
├── banking/
│   ├── __init__.py
│   ├── config.py
│   ├── db_setup.py
│   ├── exceptions.py
│   ├── validators.py
│   ├── account.py
│   ├── deposit.py
│   ├── withdraw.py
│   ├── balance.py
│   ├── history.py
│   └── display.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Database Design

The application uses four MySQL tables:

- **accounts:** Stores customer account information and balances.
- **transactions:** Stores deposits, withdrawals, and balance enquiries.
- **audit_log:** Records important account activities.
- **daily_withdrawal_limits:** Tracks daily withdrawal amounts.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd PyBank
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure MySQL

- Start your MySQL server.
- Create the database named `banking_db`.
- Configure your MySQL username and password in `banking/config.py`.
- Ensure the configured user has the necessary database permissions.

### 6. Create Database Tables

Run the following command from the project root:

```bash
python -c "from banking.db_setup import create_tables; create_tables()"
```

### 7. Run the Application

```bash
python main.py
```

## Banking Rules

| Operation | Rule |
|---|---|
| Opening deposit | Minimum ₹1,000 |
| Minimum deposit | ₹500 |
| Maximum deposit | ₹1,00,000 |
| Minimum withdrawal | ₹100 |
| Minimum remaining balance | ₹1,000 |
| Daily withdrawal limit | ₹50,000 |
| Maximum failed PIN attempts | 3 |

## Learning Outcomes

- Developed a modular Python application.
- Integrated Python with a MySQL database.
- Implemented CRUD operations.
- Used SQL transactions and commit/rollback.
- Implemented input validation and exception handling.
- Practised database design and transaction management.

## Future Enhancements

- Graphical user interface using Tkinter.
- Password/PIN reset functionality.
- Admin dashboard.
- Monthly account statements.
- Improved password and PIN hashing.
- Automated unit and integration testing.

## Author

**Jaswanth Guduru**

B.Tech – Computer Science and Engineering

---

*PyBank is an educational project developed to demonstrate Python programming, database integration, and banking transaction management.*