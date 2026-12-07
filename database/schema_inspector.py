
from database.db_connection import get_db_connection


def get_database_schema():

    conn = get_db_connection()

    if conn is None:
        return None

    try:
        cursor = conn.cursor()

        query = """
        SELECT
            table_name,
            column_name,
            data_type
        FROM information_schema.columns
        WHERE table_schema = 'public'
        ORDER BY table_name, ordinal_position;
        """

        cursor.execute(query)
        rows = cursor.fetchall()

        schema = {}

        for table, column, data_type in rows:

            if table not in schema:
                schema[table] = []

            schema[table].append({
                "column": column,
                "type": data_type
            })

        cursor.close()

        return schema

    except Exception as e:

        print("Schema inspection failed:", e)
        return None

    finally:
        conn.close()


def get_database_relationships():

    conn = get_db_connection()

    if conn is None:
        return None

    try:
        cursor = conn.cursor()

        query = """
        SELECT
            tc.table_name,
            kcu.column_name,
            tc.constraint_type,

            CASE
                WHEN tc.constraint_type = 'FOREIGN KEY'
                THEN ccu.table_name
                ELSE NULL
            END AS referenced_table,

            CASE
                WHEN tc.constraint_type = 'FOREIGN KEY'
                THEN ccu.column_name
                ELSE NULL
            END AS referenced_column

        FROM information_schema.table_constraints tc

        JOIN information_schema.key_column_usage kcu
            ON tc.constraint_catalog = kcu.constraint_catalog
            AND tc.constraint_schema = kcu.constraint_schema
            AND tc.constraint_name = kcu.constraint_name
            AND tc.table_name = kcu.table_name

        LEFT JOIN information_schema.constraint_column_usage ccu
            ON tc.constraint_catalog = ccu.constraint_catalog
            AND tc.constraint_schema = ccu.constraint_schema
            AND tc.constraint_name = ccu.constraint_name

        WHERE tc.constraint_schema = 'public'
        AND tc.constraint_type IN ('PRIMARY KEY', 'FOREIGN KEY')

        ORDER BY tc.table_name, kcu.ordinal_position;
        """

        cursor.execute(query)
        rows = cursor.fetchall()

        relationships = []

        for row in rows:

            table, column, constraint, ref_table, ref_column = row

            relationships.append({
                "table": table,
                "column": column,
                "constraint": constraint,
                "referenced_table": ref_table,
                "referenced_column": ref_column
            })

        cursor.close()

        return relationships

    except Exception as e:

        print("Relationship inspection failed:", e)
        return None

    finally:
        conn.close()
