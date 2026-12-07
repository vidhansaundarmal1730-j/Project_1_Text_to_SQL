
from database.db_connection import get_db_connection


QUERY_TIMEOUT_MS = 30000  # 30 seconds


def execute_query(query, params=None, fetch=False):

    conn = get_db_connection()

    if conn is None:
        return None

    cursor = None

    try:

        cursor = conn.cursor()

        # Set timeout for this transaction only
        cursor.execute(
            "SELECT set_config('statement_timeout', %s, true)",
            (str(QUERY_TIMEOUT_MS),)
        )

        # Execute the SQL query
        cursor.execute(query, params)

        if fetch:

            if cursor.description is None:
                raise ValueError(
                    "The query did not return any columns."
                )

            columns = [
                description[0]
                for description in cursor.description
            ]

            rows = cursor.fetchall()

            conn.commit()

            return {
                "columns": columns,
                "rows": rows
            }

        conn.commit()

        return "Query executed successfully!"

    except Exception as e:

        conn.rollback()

        print("\nQuery execution failed:")
        print(e)

        return None

    finally:

        if cursor is not None:
            cursor.close()

        conn.close()
