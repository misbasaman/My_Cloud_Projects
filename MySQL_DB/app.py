import mysql.connector
from mysql.connector import Error

try:
    conn = mysql.connector.connect(
        host='localhost',
        database='support_db',
        user='support_user',
        password='Password123!'  # Must match MySQL user password
    )

    if conn.is_connected():
        print("Connected to MySQL database")

        cursor = conn.cursor()
        # Insert a test ticket
        cursor.execute("""
            INSERT INTO tickets (title, description)
            VALUES ('Test Ticket', 'This is a test support ticket')
        """)
        conn.commit()

        # Fetch tickets
        cursor.execute("SELECT * FROM tickets")
        for row in cursor.fetchall():
            print(row)

except Error as e:
    print("Error:", e)

finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
        print("MySQL connection closed")
