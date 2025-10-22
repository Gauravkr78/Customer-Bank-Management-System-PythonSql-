from accounts import create_account, close_account
from transactions import deposit_money, withdraw_money, transfer_money, view_balance
from users import login, reset_password, update_profile
from reports import top_customers, pdf_statement_menu
from db_config import get_connection

def main():
    while True:
        print("""
===== 🏦 BANK MANAGEMENT MENU =====
1. Create New Account
2. View All Customers
3. Deposit Money
4. Withdraw Money
5. Transfer Money
6. View Balance
7. Top 5 Customers by Balance
8. Generate PDF Statement
9. Close Account
10. Reset Password
11. Exit
12. Update Profile
""")
        choice = input("Enter your choice: ")

        if choice == '1':
            create_account()
        elif choice == '2':
            conn = get_connection()
            if conn:
                cursor = conn.cursor()
                cursor.execute("SELECT customer_id, name, username, email, phone, balance, account_type FROM customers")
                rows = cursor.fetchall()
                print("\n--- All Customers ---")
                for row in rows:
                    print(f"ID: {row[0]}, Name: {row[1]}, Username: {row[2]}, Email: {row[3]}, Phone: {row[4]}, Balance: ₹{row[5]}, Type: {row[6]}")
                conn.close()
        elif choice == '3':
            deposit_money()
        elif choice == '4':
            withdraw_money()
        elif choice == '5':
            transfer_money()
        elif choice == '6':
            view_balance()
        elif choice == '7':
            top_customers()
        elif choice == '8':
            pdf_statement_menu()
        elif choice == '9':
            close_account(login)
        elif choice == '10':
            reset_password()
        elif choice == '12':
            update_profile()
        elif choice == '11':
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()
