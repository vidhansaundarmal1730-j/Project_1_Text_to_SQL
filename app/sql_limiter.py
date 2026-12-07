
import sqlglot
from sqlglot import exp


MAX_ROWS = 100


def apply_result_limit(sql_query):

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
            raise ValueError("Only one SQL statement is allowed.")

        statement = statements[0]

        if not isinstance(statement, exp.Select):
            raise ValueError("Only SELECT queries are allowed.")

        existing_limit = statement.args.get("limit")

        # Add LIMIT 100 if no limit exists
        if existing_limit is None:

            statement = statement.limit(MAX_ROWS)

        else:

            limit_value = existing_limit.expression

            # Preserve a smaller numeric LIMIT
            if (
                isinstance(limit_value, exp.Literal)
                and limit_value.is_int
            ):

                current_limit = int(limit_value.this)

                if current_limit <= MAX_ROWS:
                    pass
                else:
                    statement = statement.limit(MAX_ROWS)

            else:
                # Safely enforce the maximum for non-literal limits
                statement = statement.limit(MAX_ROWS)

        return statement.sql(dialect="postgres")

    except Exception as e:

        raise ValueError(
            f"Could not apply result limit: {e}"
        ) from e
