import sqlite3
from typing import Optional

_db_connection: Optional[sqlite3.Connection] = None

DB_FILE = "blackjack.db" 

def get_db() -> sqlite3.Connection:
    """
    Returns the SQLite database connection.
    Creates the database file and initializes the table if they don't exist.
    Uses a singleton pattern to reuse the same connection.
    
    Usage:
        from db import get_db
        db = get_db()
        cursor = db.cursor()
        # ... your queries ...
    """
    global _db_connection
    
    if _db_connection is None:
        try:
            _db_connection = sqlite3.connect(DB_FILE, check_same_thread=False)
            _db_connection.execute("PRAGMA foreign_keys = ON") 
            
            cursor = _db_connection.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS BlackJack (
                    ID INTEGER PRIMARY KEY CHECK (ID = 1),
                    score REAL DEFAULT 1000.0,
                    player TEXT DEFAULT 'No one yet',
                    password TEXT DEFAULT 'blackjacklnj'
                )
            """)
            
            cursor.execute("SELECT COUNT(*) FROM BlackJack WHERE ID = 1")
            if cursor.fetchone()[0] == 0:
                cursor.execute("""
                    INSERT INTO BlackJack (ID, score, player, password)
                    VALUES (1, 1000.0, 'No one yet', 'blackjacklnj')
                """)
            
            _db_connection.commit()
            
        except sqlite3.Error as e:
            raise
    
    return _db_connection


def close_db():
    """Closes the database connection when the application exits."""
    global _db_connection
    if _db_connection is not None:
        _db_connection.close()
        _db_connection = None
        print("Database connection closed.")