
import re

from app.gemini_client import ask_gemini


# Detect destructive requests before calling Gemini.
BLOCKED_ACTION_PATTERN = re.compile(
    r"^\s*(?:(?:please|kindly)\s+)?"
    r"(?:(?:i want to|i need to|can you|could you|please)\s+)?"
    r"(delete|remove|drop|truncate|clear|erase|update|modify|"
    r"insert|add|create|alter|change)\b",
    re.IGNORECASE
)


def check_clarification(question, schema, relationships=None):

    # Step 1: Block clearly destructive requests.
    if BLOCKED_ACTION_PATTERN.search(question):

        return (
            "BLOCK",
            "This system supports read-only queries. "
            "Database modification requests are not allowed."
        )

    # Step 2: Ask Gemini to check whether clarification is required.
    prompt = f"""
You are a clarification engine for a READ-ONLY PostgreSQL Text-to-SQL system.

Your job is to classify the user's request.

DATABASE SCHEMA:
{schema}

DATABASE RELATIONSHIPS:
{relationships}

USER QUESTION AND CLARIFICATION HISTORY:
{question}

IMPORTANT RULES:

1. Respond with exactly CLEAR if the question is sufficiently
   clear and requests only reading or retrieving database information.

2. If essential information is missing, respond:
   CLARIFY: <one short question>

3. If the user requests any database modification, respond:
   BLOCK: <short explanation>

4. BLOCK requests include:
   - DELETE or remove records.
   - DROP or TRUNCATE tables.
   - UPDATE or modify records.
   - INSERT or add records.
   - CREATE or ALTER database objects.
   - Any other operation that changes database contents or structure.

5. Never ask clarification about how to perform a blocked operation.

6. Never convert a destructive request into a SELECT query.

7. Ask only about information genuinely missing from the question.

8. Do not introduce filters or conditions the user did not request.

9. Do not repeat questions already answered.

10. For "top customers", ask which ranking metric is intended
    if it is missing. If the number is unspecified, use top 10.

11. Do not generate SQL.

12. Do not invent database tables or columns.

EXAMPLES:

Question: Show customers from Pune.
Response: CLEAR

Question: Show top customers.
Response: CLARIFY: Should customers be ranked by total spending or number of orders?

Question: Delete all customers.
Response: BLOCK: Database modification requests are not allowed.

Question: Update customer city to Mumbai.
Response: BLOCK: Database modification requests are not allowed.

Question: Show recent orders.
Response: CLARIFY: What time period should I consider recent?

Return only CLEAR, CLARIFY followed by one question,
or BLOCK followed by one explanation.

YOUR RESPONSE:
"""

    # API errors must propagate to main.py.
    response = ask_gemini(prompt)

    if not response:
        raise RuntimeError(
            "Clarification Engine returned an empty response."
        )

    response = response.strip()

    # Step 3: Handle a clear question.
    if response.upper() == "CLEAR":
        return ("CLEAR", None)

    # Step 4: Handle a clarification request.
    if response.upper().startswith("CLARIFY:"):

        clarification = response[len("CLARIFY:"):].strip()

        if clarification:
            return ("CLARIFY", clarification)

    # Step 5: Handle a blocked request.
    if response.upper().startswith("BLOCK:"):

        reason = response[len("BLOCK:"):].strip()

        if reason:
            return ("BLOCK", reason)

    # Step 6: Reject unexpected responses.
    raise RuntimeError(
        f"Unexpected Clarification Engine response: {response}"
    )
