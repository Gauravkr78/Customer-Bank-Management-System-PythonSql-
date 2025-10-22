from db_config import get_connection
import hashlib

# Hashing utility
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def login():
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        username = input("Enter username: ")
        password = input("Enter password: ")

        cursor.execute("SELECT customer_id, password_hash FROM customers WHERE username=%s", (username,))
        record = cursor.fetchone()

        if record and record[1] == hash_password(password):
            print("✅ Login successful!")
            conn.close()
            return record[0]
        else:
            print("❌ Invalid username or password.")
            conn.close()
            return None


def reset_password():
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        username = input("Enter your username: ")
        cursor.execute("SELECT customer_id, security_question, security_answer_hash FROM customers WHERE username=%s", (username,))
        record = cursor.fetchone()
        if not record:
            print("❌ Username not found.")
            conn.close()
            return

        cust_id, question, answer_hash = record
        print(f"Security Question: {question}")
        answer = input("Enter your answer: ")

        if hash_password(answer) == answer_hash:
            new_password = input("Enter new password: ")
            cursor.execute("UPDATE customers SET password_hash=%s WHERE customer_id=%s",
                           (hash_password(new_password), cust_id))
            conn.commit()
            print("✅ Password reset successfully.")
        else:
            print("❌ Incorrect answer. Password reset failed.")
        conn.close()


def update_profile():
    cust_id = login()
    if cust_id:
        conn = get_connection()
        cursor = conn.cursor()
        print("What do you want to update?\n1. Email\n2. Phone\n3. Username")
        choice = input("Enter choice (1-3): ")

        if choice == '1':
            new_email = input("Enter new email: ")
            cursor.execute("UPDATE customers SET email=%s WHERE customer_id=%s", (new_email, cust_id))
        elif choice == '2':
            new_phone = input("Enter new phone: ")
            cursor.execute("UPDATE customers SET phone=%s WHERE customer_id=%s", (new_phone, cust_id))
        elif choice == '3':
            new_username = input("Enter new username: ")
            cursor.execute("UPDATE customers SET username=%s WHERE customer_id=%s", (new_username, cust_id))
        else:
            print("❌ Invalid choice.")
            conn.close()
            return

        conn.commit()
        print("✅ Profile updated successfully!")
        conn.close()
