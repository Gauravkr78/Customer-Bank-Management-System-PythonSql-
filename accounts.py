from db_config import get_connection
from users import hash_password, login

def create_account():
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        name = input("Enter full name: ")
        username = input("Create username: ")
        password = input("Create password: ")
        email = input("Enter email: ")
        phone = input("Enter phone: ")

        # Account Type
        print("Select account type:\n1. Savings\n2. Current\n3. Fixed Deposit (FD)")
        acc_choice = input("Enter choice (1-3): ")
        account_type = "Savings" if acc_choice=="1" else "Current" if acc_choice=="2" else "FD"

        # Security question
        security_question = input("Enter a security question (for password reset): ")
        security_answer = input("Enter answer: ")

        initial_balance = float(input("Enter initial deposit: "))

        cursor.execute("""
            INSERT INTO customers (name, username, password_hash, email, phone, balance, account_type, security_question, security_answer_hash)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (name, username, hash_password(password), email, phone, initial_balance,
              account_type, security_question, hash_password(security_answer)))
        conn.commit()
        print("✅ Account created successfully!")
        conn.close()


def close_account(login_func):
    cust_id = login_func()
    if cust_id:
        conn = get_connection()
        cursor = conn.cursor()
        confirm = input("Are you sure you want to close your account? (yes/no): ")
        if confirm.lower() == "yes":
            cursor.execute("DELETE FROM customers WHERE customer_id=%s", (cust_id,))
            cursor.execute("DELETE FROM transactions WHERE customer_id=%s", (cust_id,))
            conn.commit()
            print("✅ Account closed successfully.")
        else:
            print("❌ Account closure cancelled.")
        conn.close()
