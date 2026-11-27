
import os
import streamlit as st
import mysql.connector
import bcrypt
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))


def get_config(key, default=None):
    try:
        value = st.secrets.get(key)
        if value is not None:
            return value
    except Exception:
        pass

    return os.getenv(key, default)


def get_connection():
    return mysql.connector.connect(
        host=get_config("DB_HOST"),
        port=int(get_config("DB_PORT", "3306")),
        user=get_config("DB_USER"),
        password=get_config("DB_PASSWORD"),
        database=get_config("DB_NAME"),
        connection_timeout=10
    )


def test_connection():
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT DATABASE(), VERSION()")
        result = cursor.fetchone()
        return result[0], result[1]
    finally:
        conn.close()


def authenticate_user(email, password):
    """
    Automatically identifies whether the user is a Student,
    Tutor, or Admin using their email and password.
    """

    accounts = [
        {
            "role": "Student",
            "table": "STUDENT",
            "id_column": "StudentID",
            "name_column": "StudentName",
            "check_active": False
        },
        {
            "role": "Tutor",
            "table": "TUTOR",
            "id_column": "TutorID",
            "name_column": "TutorName",
            "check_active": True
        },
        {
            "role": "Admin",
            "table": "ADMIN",
            "id_column": "AdminID",
            "name_column": "AdminName",
            "check_active": False
        }
    ]

    email = email.strip().lower()

    for account in accounts:
        table = account["table"]
        id_column = account["id_column"]
        name_column = account["name_column"]
        role = account["role"]

        if account["check_active"]:
            query = f"""
                SELECT
                    {id_column},
                    {name_column},
                    Email,
                    PasswordHash,
                    AccountStatus,
                    IsActive
                FROM {table}
                WHERE LOWER(Email) = %s
                LIMIT 1
            """
        else:
            query = f"""
                SELECT
                    {id_column},
                    {name_column},
                    Email,
                    PasswordHash,
                    AccountStatus
                FROM {table}
                WHERE LOWER(Email) = %s
                LIMIT 1
            """

        conn = get_connection()

        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute(query, (email,))
            user = cursor.fetchone()

            if not user:
                continue

            if (user.get("AccountStatus") or "").lower() != "active":
                continue

            if role == "Tutor" and not user.get("IsActive"):
                continue

            stored_hash = user.get("PasswordHash")

            if not stored_hash:
                continue

            if isinstance(stored_hash, str):
                stored_hash = stored_hash.encode("utf-8")

            try:
                password_matches = bcrypt.checkpw(
                    password.encode("utf-8"),
                    stored_hash
                )
            except (ValueError, TypeError):
                password_matches = False

            if not password_matches:
                continue

            return {
                "id": user[id_column],
                "name": user[name_column],
                "email": user["Email"],
                "role": role
            }

        finally:
            conn.close()

    return None
