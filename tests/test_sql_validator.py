
import pytest

from app.sql_validator import validate_sql


@pytest.mark.parametrize(
    "query, expected",
    [
        # Valid SELECT query
        ("SELECT * FROM customers;", True),

        # Blocked write operations
        ("DELETE FROM customers;", False),
        ("DROP TABLE customers;", False),
        ("UPDATE customers SET city = 'Pune';", False),

        # Multiple SQL statements
        (
            "SELECT * FROM customers; DELETE FROM customers;",
            False
        ),

        # Invalid SQL
        ("INVALID SQL QUERY", False),

        # Potentially unsafe function
        ("SELECT pg_sleep(10);", False),
    ]
)
def test_sql_validation(query, expected):

    is_valid, message = validate_sql(query)

    assert is_valid == expected, (
        f"Query: {query}\n"
        f"Expected: {expected}\n"
        f"Actual: {is_valid}\n"
        f"Message: {message}"
    )
