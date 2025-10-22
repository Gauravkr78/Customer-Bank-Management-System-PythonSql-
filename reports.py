from db_config import get_connection
from pdf_statement import generate_pdf_statement

def top_customers():
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT name, balance FROM customers ORDER BY balance DESC LIMIT 5")
        rows = cursor.fetchall()
        print("\n🏆 Top 5 Customers by Balance 🏆")
        for i, row in enumerate(rows, 1):
            print(f"{i}. {row[0]} - ₹{row[1]:.2f}")
        conn.close()


def pdf_statement_menu():
    cust_id = int(input("Enter Customer ID for PDF statement: "))
    generate_pdf_statement(cust_id)
