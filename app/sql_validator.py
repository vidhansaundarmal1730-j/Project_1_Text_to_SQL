
import sqlglot
from sqlglot import exp


def validate_sql(sql_query):

    if not sql_query or not sql_query.strip():
        return False, "SQL query is empty."

    try:
        # Parse SQL using PostgreSQL dialect
        statements = sqlglot.parse(
            sql_query,
            read="postgres"
        )

        # Remove empty statements
        statements = [
            statement
            for statement in statements
            if statement is not None
        ]

        # Allow only one SQL statement
        if len(statements) != 1:
            return False, "Only one SQL statement is allowed."

        statement = statements[0]

        # Allow only SELECT statements
        if not isinstance(statement, exp.Select):
            return False, "Only SELECT queries are allowed."

        # Reject SELECT INTO
        if statement.find(exp.Into):
            return False, "SELECT INTO is not allowed."

        # Block potentially dangerous PostgreSQL functions
        blocked_functions = {
            "PG_SLEEP",
            "PG_READ_FILE",
            "PG_READ_BINARY_FILE",
            "PG_LS_DIR",
            "PG_WRITE_FILE",
            "LO_IMPORT",
            "LO_EXPORT",
            "DBLINK",
            "SET_CONFIG"
        }

        for function in statement.find_all(exp.Func):

            function_name = function.sql_name().upper()

            if function_name in blocked_functions:
                return False, (
                    f"Potentially unsafe function blocked: "
                    f"{function_name}"
                )

            # Handle PostgreSQL functions represented as anonymous calls
            if isinstance(function, exp.Anonymous):
                function_name = function.name.upper()

                if function_name in blocked_functions:
                    return False, (
                        f"Potentially unsafe function blocked: "
                        f"{function_name}"
                    )

        return True, "SQL validation successful."

    except Exception as e:
        return False, f"Invalid SQL query: {e}"
