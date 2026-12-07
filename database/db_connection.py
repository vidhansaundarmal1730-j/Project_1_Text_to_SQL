
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()


def get_db_connection():

    conn = None

    try:
        conn = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
            database=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD")
        )

        # Enable read-only transactions
        conn.set_session(
            readonly=True,
            autocommit=False
        )

        return conn

    except Exception as e:

        print("Database connection failed:", e)

        if conn is not None:
            conn.close()

        return None
