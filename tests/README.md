# Text-to-SQL System with Intelligent Clarification Engine

An AI-powered Text-to-SQL application that converts natural language questions into PostgreSQL queries using Google's Gemini API.

The system includes an intelligent clarification engine, SQL validation, table access control, query limiting, read-only database execution, and query logging.

## Overview

This project allows users to interact with a PostgreSQL database using natural language instead of writing SQL queries manually.

**Example user question:**

Show customers from Pune.

**Generated SQL:**

```sql
SELECT customer_id, name, city, email
FROM customers
WHERE city = 'Pune';
```

If a question is ambiguous, the clarification engine asks the user for missing information before generating SQL.

## Key Features

- Natural language to PostgreSQL SQL conversion using Gemini.
- Intelligent clarification engine for ambiguous questions.
- Automatic database schema inspection.
- Primary key and foreign key relationship detection.
- SQL query validation using SQLGlot.
- Approved table access control.
- Automatic SQL result limiting.
- Read-only database connections.
- Query execution timeout.
- User confirmation before query execution.
- Query logging and execution status tracking.
- Automated tests using pytest.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| PostgreSQL | Database |
| Google Gemini API | SQL generation and clarification |
| SQLGlot | SQL parsing and validation |
| psycopg2 | PostgreSQL connectivity |
| pytest | Automated testing |
| python-dotenv | Environment configuration |

## Project Structure

```text
Project_1_Text_to_SQL/
│
├── app/
│   ├── clarification_engine.py
│   ├── gemini_client.py
│   ├── query_logger.py
│   ├── sql_generator.py
│   ├── sql_limiter.py
│   ├── sql_validator.py
│   └── table_access.py
│
├── database/
│   ├── db_connection.py
│   ├── query_executor.py
│   └── schema_inspector.py
│
├── logs/
│   └── query.log
│
├── tests/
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

## Installation and Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd Project_1_Text_to_SQL
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key

DB_HOST=localhost
DB_PORT=5432
DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
```

Never commit your `.env` file or expose your API key or database password.

### 6. Run the application

```bash
python main.py
```

## Running Tests

Run the complete test suite:

```bash
python -m pytest -v
```

The project currently has **30 automated tests passing**.

## Application Workflow

1. Connect to the PostgreSQL database.
2. Retrieve database schema and relationships.
3. Accept a natural language question.
4. Check whether clarification is required.
5. Generate SQL using Gemini.
6. Apply the result limit.
7. Validate the SQL query.
8. Validate access to database tables.
9. Ask for user execution confirmation.
10. Execute the query with read-only access and a timeout.
11. Display and log the results.

## Security Measures

- Only read-only database transactions are allowed through the application.
- SQL validation blocks non-SELECT statements and multiple statements.
- Table access is restricted to approved tables.
- Query result limits reduce excessive data retrieval.
- Statement timeout limits query execution duration.
- User confirmation is required before execution.

These are application-level safeguards and should be combined with appropriate PostgreSQL permissions and data-access policies.

## Future Improvements

- Web-based user interface.
- Conversation history and context management.
- Better query explanation and visualization.
- Support for additional database systems.
- Improved clarification and error-handling workflows.

## Author

Developed as a Python and Generative AI project.
