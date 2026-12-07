
import sqlglot
from sqlglot import exp


ALLOWED_TABLES = {
    "customers",
    "orders",
    "products",
    "order_items"
}

ALLOWED_SCHEMA = "public"


def validate_table_access(sql_query):

    if not sql_query or not sql_query.strip():
        return False, "SQL query is empty."

    try:

        statements = sqlglot.parse(
            sql_query,
            read="postgres"
        )

        statements = [
            statement
            for statement in statements
            if statement is not None
        ]

        if len(statements) != 1:
            return False, "Only one SQL statement is allowed."

        statement = statements[0]

        if not isinstance(statement, exp.Select):
            return False, "Only SELECT queries are allowed."

        # Collect CTE names so they are not mistaken for database tables
        cte_names = set()

        for cte in statement.find_all(exp.CTE):

            alias = cte.alias

            if alias:
                cte_names.add(alias.lower())

        # Check every referenced table
        for table in statement.find_all(exp.Table):

            table_name = table.name
            schema_name = table.db
            database_name = table.catalog

            # Ignore references to CTEs
            if table_name.lower() in cte_names:
                continue

            # Reject database-qualified references
            if database_name:
                return False, (
                    f"Database-qualified access is not allowed: "
                    f"{database_name}"
                )

            # Allow only the public schema
            if schema_name and schema_name != ALLOWED_SCHEMA:
                return False, (
                    f"Access to schema '{schema_name}' is not allowed."
                )

            # Check table allowlist
            identifier = table.this

            if identifier.args.get("quoted"):
                allowed = table_name in ALLOWED_TABLES
            else:
                allowed = table_name.lower() in ALLOWED_TABLES

            if not allowed:
                return False, (
                    f"Access to table '{table_name}' is not allowed."
                )

        return True, "Table access validation successful."

    except Exception as e:

        return False, f"Table access validation failed: {e}"
