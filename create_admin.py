import bcrypt
from db import get_connection

ADMIN_NAME = "CMED Administrator"
EMAIL = "admin@cmed.edu"
PASSWORD = "CmedAdmin@123"

conn = get_connection()
cursor = conn.cursor()

try:
    cursor.execute(
        "SELECT AdminID FROM ADMIN WHERE Email = %s",
        (EMAIL,)
    )

    existing = cursor.fetchone()

    password_hash = bcrypt.hashpw(
        PASSWORD.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    if existing:
        cursor.execute("""
            UPDATE ADMIN
            SET AdminName = %s,
                PasswordHash = %s,
                AccountStatus = 'Active'
            WHERE Email = %s
        """, (ADMIN_NAME, password_hash, EMAIL))
        print("Existing Admin account updated.")
    else:
        cursor.execute("""
            INSERT INTO ADMIN
                (AdminName, Email, PasswordHash, AccountStatus)
            VALUES (%s, %s, %s, 'Active')
        """, (ADMIN_NAME, EMAIL, password_hash))
        print("Admin account created successfully.")

    conn.commit()

except Exception as error:
    conn.rollback()
    print("Error:", error)

finally:
    cursor.close()
    conn.close()