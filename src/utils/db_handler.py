import sqlite3
import logging
from src.utils.config import Config

logger = logging.getLogger(__name__)

class DatabaseHandler:
    """
    Handles database operations for validation. Uses SQLite by default,
    but can be expanded to connect to PostgreSQL, MySQL, etc.
    """
    def __init__(self, db_path: str = Config.DB_PATH):
        self.db_path = db_path
        self.connection = None
        self.cursor = None

    def __enter__(self):
        logger.info(f"Connecting to database at {self.db_path}")
        self.connection = sqlite3.connect(self.db_path)
        # Enable dict-like row factory for access by column name
        self.connection.row_factory = sqlite3.Row
        self.cursor = self.connection.cursor()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.connection:
            if exc_type:
                logger.error(f"Transaction failed, rolling back. Error: {exc_val}")
                self.connection.rollback()
            else:
                self.connection.commit()
                logger.debug("Transaction committed successfully")
            self.connection.close()
            logger.info("Database connection closed")

    def execute_query(self, query: str, params: tuple = ()) -> list:
        """Execute a SELECT query and return all results as dictionary list."""
        logger.info(f"Executing query: {query} with params {params}")
        self.cursor.execute(query, params)
        rows = self.cursor.fetchall()
        return [dict(row) for row in rows]

    def execute_update(self, query: str, params: tuple = ()) -> int:
        """Execute an INSERT, UPDATE, or DELETE query and return the rowcount."""
        logger.info(f"Executing update: {query} with params {params}")
        self.cursor.execute(query, params)
        return self.cursor.rowcount
