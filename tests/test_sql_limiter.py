
import pytest

from app.sql_limiter import apply_result_limit


def test_adds_limit_when_missing():
    query = "SELECT * FROM customers"

    result = apply_result_limit(query)

    assert "LIMIT 100" in result.upper()


def test_preserves_smaller_limit():
    query = "SELECT * FROM customers LIMIT 10"

    result = apply_result_limit(query)

    assert "LIMIT 10" in result.upper()


def test_reduces_larger_limit():
    query = "SELECT * FROM customers LIMIT 500"

    result = apply_result_limit(query)

    assert "LIMIT 100" in result.upper()


def test_rejects_delete_query():
    query = "DELETE FROM customers"

    with pytest.raises(ValueError):
        apply_result_limit(query)


def test_rejects_multiple_statements():
    query = "SELECT * FROM customers; SELECT * FROM orders;"

    with pytest.raises(ValueError):
        apply_result_limit(query)
