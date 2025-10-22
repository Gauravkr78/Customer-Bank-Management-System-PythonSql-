from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from datetime import datetime
from db_config import get_connection
import os

def generate_pdf_statement(cust_id):
    conn = get_connection()
    if conn:
        cursor = conn.cursor()

        # Customer details
        cursor.execute("SELECT name, email, phone, balance FROM customers WHERE customer_id = %s", (cust_id,))
        customer = cursor.fetchone()
        if not customer:
            print("❌ Customer not found.")
            conn.close()
            return
        name, email, phone, balance = customer

        # Transactions
        cursor.execute("""
            SELECT transaction_type, amount, transaction_date
            FROM transactions
            WHERE customer_id = %s
            ORDER BY transaction_date DESC
        """, (cust_id,))
        transactions = cursor.fetchall()
        conn.close()

        # Totals
        total_deposit = sum(t[1] for t in transactions if t[0] == "Deposit")
        total_withdraw = sum(t[1] for t in transactions if t[0] == "Withdraw")

        # PDF
        file_name = f"Statement_{name.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        pdf = canvas.Canvas(file_name, pagesize=A4)
        width, height = A4

        # Logo (optional)
        logo_path = "bank_logo.png"
        if os.path.exists(logo_path):
            pdf.drawImage(logo_path, 50, 760, width=100, height=50)
        pdf.setFont("Helvetica-Bold", 16)
        pdf.drawString(200, 780, "🏦 Bank Account Statement")

        # Customer info
        pdf.setFont("Helvetica", 12)
        pdf.drawString(50, 720, f"Name: {name}")
        pdf.drawString(50, 705, f"Email: {email}")
        pdf.drawString(50, 690, f"Phone: {phone}")
        pdf.drawString(50, 675, f"Current Balance: ₹{balance:.2f}")
        pdf.drawString(50, 660, f"Generated On: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

        # Table header
        y_start = 630
        pdf.setFont("Helvetica-Bold", 12)
        pdf.drawString(50, y_start, "Date")
        pdf.drawString(200, y_start, "Type")
        pdf.drawString(350, y_start, "Amount (₹)")
        pdf.line(45, y_start-5, 550, y_start-5)

        # Transactions
        pdf.setFont("Helvetica", 11)
        y = y_start - 25
        for t_type, amt, t_date in transactions:
            if y < 100:
                pdf.showPage()
                y = 800
                pdf.setFont("Helvetica", 11)
            pdf.drawString(50, y, str(t_date))
            pdf.drawString(200, y, t_type)
            pdf.drawString(350, y, f"{amt:.2f}")
            pdf.line(45, y-5, 550, y-5)
            y -= 20

        # Summary
        y -= 20
        pdf.setFont("Helvetica-Bold", 12)
        pdf.drawString(50, y, f"Total Deposits: ₹{total_deposit:.2f}")
        y -= 20
        pdf.drawString(50, y, f"Total Withdrawals: ₹{total_withdraw:.2f}")
        y -= 20
        pdf.drawString(50, y, f"Final Balance: ₹{balance:.2f}")

        pdf.save()
        print(f"✅ PDF statement generated successfully: {file_name}")


# Independent testing
if __name__ == "__main__":
    cust_id = int(input("Enter Customer ID to generate PDF statement: "))
    generate_pdf_statement(cust_id)
