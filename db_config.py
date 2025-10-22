import mysql.connector
from mysql.connector import Error

def get_connection():
    """
    Returns a MySQL database connection.
    Update host, user, password, database as needed.
    """
    try:
        conn = mysql.connector.connect(
            host="localhost",    # MySQL host
            user="root",         # MySQL username
            password="8434",         # MySQL password
            database="bank_system"
        )
        return conn
    except Error as e:
        print(f"❌ Database connection error: {e}")
        return None
