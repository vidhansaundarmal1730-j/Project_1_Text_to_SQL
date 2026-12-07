
from app.query_logger import log_query


def test_logs_successful_query(tmp_path):

    question = "Show customers from Pune"
    sql_query = "SELECT * FROM customers LIMIT 100"
    status = "SUCCESS"

    log_query(question, sql_query, status)

    with open("logs/query.log", "r", encoding="utf-8") as file:
        content = file.read()

    assert question in content
    assert sql_query in content
    assert status in content


def test_logs_cancelled_query():

    question = "Show all customers"
    sql_query = "SELECT * FROM customers LIMIT 100"
    status = "EXECUTION_CANCELLED"

    log_query(question, sql_query, status)

    with open("logs/query.log", "r", encoding="utf-8") as file:
        content = file.read()

    assert question in content
    assert status in content
