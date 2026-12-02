
from getpass import getpass

from banking.account import create_account, authenticate_account
from banking.deposit import deposit_money
from banking.withdraw import withdraw_money
from banking.balance import check_balance
from banking.history import get_transaction_history, get_account_summary


def open_account():

    print("\n========== OPEN NEW ACCOUNT ==========")

    holder_name = input("Enter Account Holder Name: ")
    pin = input("Create 4-digit PIN: ")
    account_type = input("Enter Account Type (SAVINGS/CURRENT): ")
    opening_deposit = input("Enter Opening Deposit: ")

    try:
        account_no = create_account(
            holder_name,
            pin,
            account_type,
            opening_deposit
        )

        print("\nAccount Created Successfully!")
        print("Your Account Number:", account_no)

    except Exception as e:
        print("Error:", e)


def login():

    print("\n========== CUSTOMER LOGIN ==========")

    account_no = input("Enter Account Number: ")
    pin = input("Enter PIN: ")

    try:
        account = authenticate_account(account_no, pin)

        print("\nLogin Successful!")
        print("Welcome", account["holder_name"])

        account_menu(account_no)

    except Exception as e:
        print("Login Failed:", e)


def account_menu(account_no):

    while True:

        print("\n========== PYBANK ACCOUNT MENU ==========")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Transaction History")
        print("5. Account Summary")
        print("6. Logout")

        choice = input("Enter Your Choice: ")

        
        if choice == "1":

            amount = input("Enter Deposit Amount: ")

            try:
                receipt = deposit_money(account_no, amount)

                print("\n========== DEPOSIT RECEIPT ==========")
                print("Account Number:", receipt["account_no"])
                print("Transaction ID:", receipt["transaction_id"])
                print("Transaction Type:", receipt["transaction_type"])
                print("Deposited Amount: Rs.", receipt["amount"])
                print("Available Balance: Rs.", receipt["balance"])
                print("Transaction Date:", receipt["date"])
                print("=====================================")
                print("Deposit Completed Successfully!")

            except Exception as e:
                print("Deposit Failed:", e)


        
        elif choice == "2":

            amount = input("Enter Withdrawal Amount: ")

            try:
                receipt = withdraw_money(account_no, amount)

                print("\n========== WITHDRAWAL RECEIPT ==========")
                print("Account Number:", receipt["account_no"])
                print("Transaction ID:", receipt["transaction_id"])
                print("Transaction Type:", receipt["transaction_type"])
                print("Withdrawn Amount: Rs.", receipt["amount"])
                print("Remaining Balance: Rs.", receipt["balance"])
                print("Transaction Date:", receipt["date"])
                print("========================================")
                print("Withdrawal Completed Successfully!")

            except Exception as e:
                print("Withdrawal Failed:", e)


        elif choice == "3":

            try:
                result = check_balance(account_no)

                print("\n========== ACCOUNT DETAILS ==========")
                print("Account Number:", result["account_no"])
                print("Account Type:", result["account_type"])
                print("Account Status:", result["status"])
                print("Available Balance:", result["balance"])

            except Exception as e:
                print("Error:", e)

        elif choice == "4":

            try:
                transactions = get_transaction_history(account_no)

                print("\n========== TRANSACTION HISTORY ==========")

                if not transactions:
                    print("No transactions found.")

                for txn in transactions:
                    print("\nTransaction ID:", txn["txn_id"])
                    print("Type:", txn["txn_type"])
                    print("Amount:", txn["amount"])
                    print("Balance After:", txn["balance_after"])
                    print("Date:", txn["txn_date"])

            except Exception as e:
                print("Error:", e)

        elif choice == "5":

            try:
                summary = get_account_summary(account_no)

                print("\n========== ACCOUNT SUMMARY ==========")
                print("Total Deposits:", summary["total_deposits"])
                print("Total Withdrawals:", summary["total_withdrawals"])
                print("Deposit Count:", summary["deposit_count"])
                print("Withdrawal Count:", summary["withdrawal_count"])

            except Exception as e:
                print("Error:", e)

        elif choice == "6":

            print("Logged out successfully!")
            break

        else:
            print("Invalid choice. Please try again.")


def main():

    while True:

        print("\n========== WELCOME TO PYBANK ==========")
        print("1. Open New Account")
        print("2. Login to Existing Account")
        print("3. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            open_account()

        elif choice == "2":
            login()

        elif choice == "3":
            print("Thank you for choosing PyBank!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
