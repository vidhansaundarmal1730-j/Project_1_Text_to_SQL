# Text-to-SQL System with Intelligent Clarification Engine

An AI-powered Text-to-SQL application that converts natural language questions into PostgreSQL queries using Google's Gemini API.

The system includes an intelligent clarification engine, SQL validation, table access control, query limiting, and read-only database execution.

## 1. Overview

This project allows users to interact with a PostgreSQL database using natural language instead of writing SQL queries manually.

**Example:**

**User question:**
> Show customers from Pune.

**Generated SQL:**
```sql
SELECT customer_id, name, city, email
FROM customers
WHERE city = 'Pune';
```

If a question is ambiguous, the clarification engine asks the user for the missing information before generating SQL.

## 2. Key Features

- **Natural Language to SQL:** Converts user questions into PostgreSQL queries using Gemini.
- **Intelligent Clarification Engine:** Identifies ambiguous questions and asks follow-up questions.
- **Schema Inspection:** Retrieves database tables, columns, and data types.
- **Relationship Detection:** Identifies primary keys and foreign keys to support accurate JOIN generation.
- **SQL Validation:** Checks generated SQL and blocks invalid or disallowed statements.
- **Table Access Control:** Restricts queries to approved database tables.
- **Query Limiting:** Applies query limits to help control large result sets.
- **Read-Only Execution:** Uses read-only database transactions to prevent write operations through the application.
- **Query Logging:** Maintains a log of executed queries.
- **Automated Testing:** Uses pytest to test application components and safety controls.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Google Gemini API | SQL generation and clarification |
| PostgreSQL | Relational database |
| Psycopg2 | PostgreSQL connectivity |
| SQLGlot | SQL parsing and validation |
| Python-dotenv | Environment variable management |
| Pytest | Automated testing |

## 4. Project Structure

```text
Project_1_Text_to_SQL/
│
├── app/
│   ├── __init__.py
│   ├── gemini_client.py
│   ├── clarification_engine.py
│   ├── query_logger.py
│   ├── sql_generator.py
│   ├── sql_limiter.py
│   ├── sql_validator.py
│   └── table_access.py
│
├── database/
│   ├── __init__.py
│   ├── db_connection.py
│   ├── query_executor.py
│   └── schema_inspector.py
│
├── logs/
│   └── query.log
│
├── tests/
│   ├── __init__.py
│   ├── test_clarification_engine.py
│   ├── test_query_logger.py
│   ├── test_read_only.py
│   ├── test_schema_relationships.py
│   ├── test_sql_limiter.py
│   ├── test_sql_validator.py
│   └── test_table_access.py
│
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## 5. Database Schema

The project uses PostgreSQL with the following tables:

- **customers:** Customer information.
- **orders:** Customer order information.
- **products:** Product details and prices.
- **order_items:** Products and quantities associated with orders.

### Table Relationships

- customers → orders
- orders → order_items
- products → order_items

The schema inspector retrieves table structures and key relationships dynamically.

## 6. Installation and Setup

### Step 1: Clone the repository

```bash
git clone <your-repository-url>
cd Project_1_Text_to_SQL
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\Activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key

DB_HOST=localhost
DB_PORT=5432
DB_NAME=your_database_name
DB_USER=your_database_username
DB_PASSWORD=your_database_password
```

Use your own credentials. Never upload your actual `.env` file or API key to GitHub.

### Step 5: Run the application

```bash
python main.py
```

## 7. Application Workflow

1. Connect to the PostgreSQL database.
2. Retrieve database schema and relationships.
3. Accept a natural language question.
4. Check whether clarification is required.
5. Generate a PostgreSQL query using Gemini.
6. Validate the generated SQL.
7. Check table access permissions and query limits.
8. Ask the user for execution confirmation.
9. Execute the query using a read-only connection.
10. Display the query results and maintain query logs.

## 8. Running Tests

Run the complete test suite:

```bash
python -m pytest -v
```

The project tests cover:

- Clarification engine
- SQL validation
- SQL query limiting
- Table access control
- Read-only database execution
- Schema relationships
- Query logging

**Latest test result:** 30 tests passed.

## 9. Security Considerations

The application includes multiple protective layers:

- Only SELECT queries are permitted by the SQL validator.
- Multiple SQL statements are rejected.
- Selected potentially unsafe PostgreSQL functions are blocked.
- Unauthorized table access is restricted.
- Query limits help control result sizes.
- Database connections use read-only transactions.

These are application-level safeguards and should be supplemented with appropriate PostgreSQL role permissions and production security controls.

## 10. Future Enhancements

- Web-based interface using Streamlit or FastAPI.
- Conversation history and contextual follow-up questions.
- Improved handling of complex natural language questions.
- Query explanation and optimization.
- More comprehensive security and integration testing.
- Support for additional database systems.

## 11. Author

**Project:** Text-to-SQL System with Intelligent Clarification Engine

**Domain:** Generative AI, Natural Language Processing, Database Systems