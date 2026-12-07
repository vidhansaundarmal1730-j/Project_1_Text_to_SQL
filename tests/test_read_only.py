
from database.db_connection import get_db_connection


def test_read_only():

    conn = get_db_connection()

    if conn is None:
        print("Database connection failed.")
        return

    cursor = conn.cursor()

    try:

        cursor.execute("""
            CREATE TABLE read_only_test_probe (
                id INTEGER
            );
        """)

        print("FAIL: Write operation was allowed.")

    except Exception as e:

        print("PASS: PostgreSQL blocked the write operation.")
        print("Database message:", e)

    finally:

        conn.rollback()
        cursor.close()
        conn.close()


if __name__ == "__main__":
    test_read_only()
