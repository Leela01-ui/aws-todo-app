
import os
import mysql.connector
from mysql.connector import Error


def get_db_connection():
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST", "127.0.0.1"),
            user=os.getenv("DB_USER", "todo_user"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_NAME", "todo_db"),
            port=int(os.getenv("DB_PORT", "3306"))
        )
        return connection

    except Error as error:
        print("Database connection failed:", error)
        raise

