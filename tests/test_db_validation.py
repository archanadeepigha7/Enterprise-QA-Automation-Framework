import pytest
from src.utils.db_handler import DatabaseHandler
from src.utils.logger import logger

@pytest.mark.db
def test_database_persistence():
    """
    Test simulating a database record creation and verifying persistence.
    """
    logger.info("Initializing DB validation test")
    
    # Using context manager to open/close DB connection safely
    with DatabaseHandler() as db:
        # Create a temp table for demonstration if not exists
        db.execute_update(
            "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT, email TEXT)"
        )
        
        # Clear database to start clean
        db.execute_update("DELETE FROM users")
        
        # Insert a user record
        inserted_rows = db.execute_update(
            "INSERT INTO users (name, email) VALUES (?, ?)", 
            ("Alice", "alice@example.com")
        )
        assert inserted_rows == 1, "Expected 1 row to be inserted"
        
        # Fetch the user to verify persistence
        results = db.execute_query("SELECT name, email FROM users WHERE name = ?", ("Alice",))
        assert len(results) == 1, "Expected exactly 1 result row"
        assert results[0]["name"] == "Alice", "Name does not match"
        assert results[0]["email"] == "alice@example.com", "Email does not match"
        
        # Clean up table
        db.execute_update("DROP TABLE users")
        
    logger.info("DB validation test completed successfully")
