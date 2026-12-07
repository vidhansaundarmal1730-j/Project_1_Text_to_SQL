
from app.sql_generator import generate_sql
from app.clarification_engine import check_clarification
from app.sql_validator import validate_sql
from app.sql_limiter import apply_result_limit
from app.table_access import validate_table_access
from app.query_logger import log_query

from database.schema_inspector import (
    get_database_schema,
    get_database_relationships
)

from database.query_executor import execute_query


def safe_log(question, sql_query, status):
    """Record an event without crashing the application."""

    try:
        log_query(question, sql_query, status)

    except Exception as e:
        print("Warning: Could not write query log:", e)


def display_results(result):

    if result is None:
        print("Query execution failed.")
        return

    columns = result["columns"]
    rows = result["rows"]

    if not rows:
        print("No records found.")
        return

    formatted_rows = []

    for row in rows:

        formatted_row = []

        for value in row:

            if value is None:
                formatted_row.append("NULL")

            elif isinstance(value, float):
                formatted_row.append(f"{value:,.2f}")

            elif hasattr(value, "as_tuple"):
                formatted_row.append(f"{value:,.2f}")

            else:
                formatted_row.append(str(value))

        formatted_rows.append(formatted_row)

    widths = []

    for index, column in enumerate(columns):

        max_width = len(column)

        for row in formatted_rows:
            max_width = max(max_width, len(row[index]))

        widths.append(max_width)

    border = "+-" + "-+-".join(
        "-" * width for width in widths
    ) + "-+"

    print(border)

    header = "| " + " | ".join(
        columns[i].ljust(widths[i])
        for i in range(len(columns))
    ) + " |"

    print(header)
    print(border)

    for row in formatted_rows:

        line = "| " + " | ".join(
            row[i].ljust(widths[i])
            for i in range(len(row))
        ) + " |"

        print(line)

    print(border)
    print(f"\nTotal records: {len(rows)}")


def main():

    print("Reading Database Schema...\n")

    # Step 1: Retrieve database schema.
    schema = get_database_schema()

    if not schema:
        print("Could not read database schema.")
        return

    # Step 2: Retrieve database relationships.
    print("Reading Database Relationships...\n")

    relationships = get_database_relationships()

    if relationships is None:
        print("Could not read database relationships.")
        return

    # Step 3: Display database tables.
    print("DATABASE TABLES:")

    for table, columns in schema.items():

        print(f"\nTable: {table}")

        for column in columns:
            print(column["column"], "-", column["type"])

    # Step 4: Display relationships.
    print("\nDATABASE RELATIONSHIPS:")

    for item in relationships:

        print(
            f"{item['table']}.{item['column']} "
            f"--> {item['constraint']}"
        )

        if item["referenced_table"]:

            print(
                f"    References: "
                f"{item['referenced_table']}."
                f"{item['referenced_column']}"
            )

    # Step 5: Accept user's question.
    question = input("\nEnter your question: ").strip()

    if not question:
        print("Please enter a valid question.")
        return

    sql_query = None

    # Step 6: Check clarification and read-only policy.
    clarification_count = 0
    max_clarifications = 3

    while clarification_count < max_clarifications:

        try:

            status, message = check_clarification(
                question,
                schema,
                relationships
            )

        except Exception as e:

            print("\nUnable to check your question.")
            print(e)
            print("SQL generation blocked for safety.")

            safe_log(
                question,
                None,
                "CLARIFICATION_FAILED"
            )

            return

        # Stop immediately if the request is destructive.
        if status == "BLOCK":

            print("\nRequest blocked:")
            print(message)
            print("Only read-only database queries are supported.")

            safe_log(
                question,
                None,
                "READ_ONLY_REQUEST_BLOCKED"
            )

            return

        # Continue if the question is clear.
        if status == "CLEAR":

            print("\nYour question is clear.")
            break

        # Ask the user for missing information.
        if status == "CLARIFY":

            print("\nClarification required:")
            print(message)

            answer = input("\nYour answer: ").strip()

            if not answer:

                print("No clarification provided. Process cancelled.")

                safe_log(
                    question,
                    None,
                    "CLARIFICATION_CANCELLED"
                )

                return

            question = (
                question
                + "\nAdditional clarification: "
                + answer
            )

            clarification_count += 1

    else:

        print("\nMaximum clarification limit reached.")
        print("Please try asking a more specific question.")

        safe_log(
            question,
            None,
            "MAX_CLARIFICATIONS_REACHED"
        )

        return

    # Step 7: Generate SQL.
    print("\nGenerating SQL using Gemini...")

    try:

        sql_query = generate_sql(
            question,
            schema,
            relationships
        )

    except Exception as e:

        print("\nSQL generation failed.")
        print(e)
        print("Please try again later.")

        safe_log(
            question,
            None,
            "SQL_GENERATION_FAILED"
        )

        return

    if not sql_query:

        print("Gemini returned an empty SQL query.")

        safe_log(
            question,
            None,
            "EMPTY_SQL_RESPONSE"
        )

        return

    print("\nGenerated SQL Query:")
    print(sql_query)

    # Step 8: Apply result limit.
    print("\nApplying result limit...")

    try:

        sql_query = apply_result_limit(sql_query)

    except Exception as e:

        print("\nCould not safely apply result limit.")
        print(e)
        print("Query execution blocked.")

        safe_log(
            question,
            sql_query,
            "RESULT_LIMIT_FAILED"
        )

        return

    print("\nFinal SQL Query:")
    print(sql_query)

    # Step 9: Validate SQL.
    print("\nValidating SQL...")

    is_valid, message = validate_sql(sql_query)

    if not is_valid:

        print("\nSQL validation failed:")
        print(message)
        print("Query execution blocked.")

        safe_log(
            question,
            sql_query,
            "SQL_VALIDATION_FAILED"
        )

        return

    print(message)

    # Step 10: Validate table access.
    print("\nValidating table access...")

    is_allowed, access_message = validate_table_access(sql_query)

    if not is_allowed:

        print("\nTable access validation failed:")
        print(access_message)
        print("Query execution blocked.")

        safe_log(
            question,
            sql_query,
            "TABLE_ACCESS_REJECTED"
        )

        return

    print(access_message)

    # Step 11: Ask for execution confirmation.
    confirm = input(
        "\nDo you want to execute this query? (yes/no): "
    )

    if confirm.strip().lower() != "yes":

        print("Query execution cancelled.")

        safe_log(
            question,
            sql_query,
            "EXECUTION_CANCELLED"
        )

        return

    # Step 12: Execute SQL.
    result = execute_query(sql_query, fetch=True)

    # Step 13: Log execution result.
    if result is None:

        safe_log(
            question,
            sql_query,
            "EXECUTION_FAILED"
        )

    else:

        safe_log(
            question,
            sql_query,
            "SUCCESS"
        )

    # Step 14: Display results.
    print("\nQuery Results:\n")

    display_results(result)


if __name__ == "__main__":
    main()
