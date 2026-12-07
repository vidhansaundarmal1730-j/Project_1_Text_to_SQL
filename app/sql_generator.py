
from app.gemini_client import ask_gemini


def generate_sql(question, schema, relationships):

    prompt = f"""
You are an expert PostgreSQL SQL developer.

Your task is to convert the user's natural language
question into a valid PostgreSQL SQL query.

DATABASE SCHEMA:
{schema}

DATABASE RELATIONSHIPS:
{relationships}

USER QUESTION:
{question}

RULES:

1. Generate only a valid PostgreSQL SQL query.
2. Do not explain the query.
3. Do not use Markdown code blocks.
4. Use only the tables and columns provided in the schema.
5. Do not invent table names or column names.
6. Generate only SELECT queries.
7. Use the provided primary keys and foreign keys
   to identify correct JOIN conditions.
8. Do not guess relationships between tables.
9. Use appropriate JOINs, GROUP BY, ORDER BY,
   aggregate functions and subqueries when required.
10. Ensure the query answers the user's question.
11. Never generate INSERT, UPDATE, DELETE, DROP,
    ALTER, CREATE or TRUNCATE statements.
12. Do not generate multiple SQL statements.

Return only the SQL query.

SQL QUERY:
"""

    sql_query = ask_gemini(prompt)

    return sql_query.strip()
