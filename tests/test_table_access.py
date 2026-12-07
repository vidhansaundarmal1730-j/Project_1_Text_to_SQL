
import pytest

from app.table_access import validate_table_access


@pytest.mark.parametrize(
    "query",
    [
        "SELECT * FROM customers",
        "SELECT * FROM public.customers",
        """
        SELECT c.name, o.total_amount
        FROM customers c
        JOIN orders o
        ON c.customer_id = o.customer_id
        """,
        """
        SELECT * FROM products
        """
    ]
)
def test_allows_approved_tables(query):

    is_valid, message = validate_table_access(query)

    assert is_valid is True


@pytest.mark.parametrize(
    "query",
    [
        "SELECT * FROM employees",
        "SELECT * FROM information_schema.tables",
        "SELECT * FROM private.customers",
        "DELETE FROM customers",
        "SELECT * FROM customers; SELECT * FROM orders"
    ]
)
def test_blocks_unauthorized_queries(query):

    is_valid, message = validate_table_access(query)

    assert is_valid is False
