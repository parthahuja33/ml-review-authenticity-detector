"""
Database configuration and session management.
"""
import sqlite3
from contextlib import contextmanager
from typing import Generator
from app.core.config import settings


class Database:
    """Database connection manager."""
    
    def __init__(self, db_path: str = "sqlLite.db"):
        self.db_path = db_path
        self._init_database()
    
    def _init_database(self):
        """Initialize database tables if they don't exist."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Create customers table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS customers(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username VARCHAR(20) UNIQUE NOT NULL,
                    password VARCHAR(255) NOT NULL,
                    email VARCHAR(40) NOT NULL
                )
            """)
            
            # Create products table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS products(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name VARCHAR(100) NOT NULL,
                    price VARCHAR(20) NOT NULL,
                    description VARCHAR(500)
                )
            """)
            
            # Create reviews table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS reviews(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    customer VARCHAR(20) NOT NULL,
                    name VARCHAR(100) NOT NULL,
                    type VARCHAR(20) NOT NULL,
                    rating VARCHAR(10),
                    review VARCHAR(1000) NOT NULL,
                    FOREIGN KEY (customer) REFERENCES customers(username)
                )
            """)
            
            conn.commit()
    
    @contextmanager
    def get_connection(self) -> Generator[sqlite3.Connection, None, None]:
        """Get database connection context manager."""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
        finally:
            conn.close()


# Global database instance
db = Database()


def get_db() -> Generator[sqlite3.Connection, None, None]:
    """Dependency for getting database connection."""
    with db.get_connection() as conn:
        yield conn

