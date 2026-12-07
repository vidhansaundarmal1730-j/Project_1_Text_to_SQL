
import logging
import os


# Create logs directory if it does not exist
LOG_DIRECTORY = "logs"
os.makedirs(LOG_DIRECTORY, exist_ok=True)

LOG_FILE = os.path.join(LOG_DIRECTORY, "query.log")


# Configure logger
logger = logging.getLogger("TextToSQL")
logger.setLevel(logging.INFO)

# Prevent duplicate handlers
if not logger.handlers:

    file_handler = logging.FileHandler(
        LOG_FILE,
        encoding="utf-8"
    )

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)


def log_query(question, sql_query, status):

    logger.info(
        "\nUSER QUESTION: %s\n"
        "GENERATED SQL: %s\n"
        "EXECUTION STATUS: %s\n"
        "----------------------------------------",
        question,
        sql_query if sql_query else "Not generated",
        status
    )
