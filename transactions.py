from db_config import get_connection
from users import login

def check_low_balance(cust_id, threshold=500):
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT name, balance FROM customers WHERE customer_id=%s", (cust_id,))
        customer = cursor.fetchone()
        if customer and customer[1] < threshold:
            print(f"⚠️ Low Balance Alert! {customer[0]}'s balance is ₹{customer[1]:.2f} (Below ₹{threshold})")
        conn.close()


def deposit_money():
    cust_id = login()
    if cust_id:
        conn = get_connection()
        cursor = conn.cursor()
        amount = float(input("Enter deposit amount: "))
        cursor.execute("UPDATE customers SET balance = balance + %s WHERE customer_id = %s", (amount, cust_id))
        cursor.execute("INSERT INTO transactions (customer_id, transaction_type, amount) VALUES (%s, 'Deposit', %s)",
                       (cust_id, amount))
        conn.commit()
        print("✅ Deposit successful!")
        check_low_balance(cust_id)
        conn.close()


def withdraw_money():
    cust_id = login()
    if cust_id:
        conn = get_connection()
        cursor = conn.cursor()
        amount = float(input("Enter withdrawal amount: "))
        cursor.execute("SELECT balance FROM customers WHERE customer_id = %s", (cust_id,))
        bal = cursor.fetchone()
        if bal and bal[0] >= amount:
            cursor.execute("UPDATE customers SET balance = balance - %s WHERE customer_id = %s", (amount, cust_id))
            cursor.execute("INSERT INTO transactions (customer_id, transaction_type, amount) VALUES (%s, 'Withdraw', %s)",
                           (cust_id, amount))
            conn.commit()
            print("✅ Withdrawal successful!")
            check_low_balance(cust_id)
        else:
            print("❌ Insufficient balance.")
        conn.close()


def transfer_money():
    sender_id = login()
    if sender_id:
        conn = get_connection()
        cursor = conn.cursor()
        receiver_username = input("Enter receiver's username: ")
        amount = float(input("Enter amount to transfer: "))

        cursor.execute("SELECT customer_id FROM customers WHERE username=%s", (receiver_username,))
        receiver = cursor.fetchone()
        if not receiver:
            print("❌ Receiver not found.")
            conn.close()
            return

        receiver_id = receiver[0]
        cursor.execute("SELECT balance FROM customers WHERE customer_id=%s", (sender_id,))
        sender_bal = cursor.fetchone()[0]

        if sender_bal < amount:
            print("❌ Insufficient balance!")
        else:
            cursor.execute("UPDATE customers SET balance = balance - %s WHERE customer_id=%s", (amount, sender_id))
            cursor.execute("UPDATE customers SET balance = balance + %s WHERE customer_id=%s", (amount, receiver_id))
            cursor.execute("INSERT INTO transactions (customer_id, transaction_type, amount) VALUES (%s, 'Withdraw', %s)", (sender_id, amount))
            cursor.execute("INSERT INTO transactions (customer_id, transaction_type, amount) VALUES (%s, 'Deposit', %s)", (receiver_id, amount))
            conn.commit()
            print(f"✅ ₹{amount} transferred successfully to {receiver_username}!")
            check_low_balance(sender_id)
            check_low_balance(receiver_id)
        conn.close()


def view_balance():
    cust_id = login()
    if cust_id:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT name, balance FROM customers WHERE customer_id=%s", (cust_id,))
        row = cursor.fetchone()
        print(f"Name: {row[0]} | Current Balance: ₹{row[1]:.2f}")
        conn.close()
