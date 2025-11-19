"""
CRUD operations for database entities.
"""
import sqlite3
from typing import Optional, List, Dict, Any
import pandas as pd


class CRUDCustomer:
    """CRUD operations for customers."""
    
    @staticmethod
    def create(conn: sqlite3.Connection, username: str, password: str, email: str) -> bool:
        """Create a new customer."""
        try:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO customers (username, password, email) VALUES (?, ?, ?)",
                (username, password, email)
            )
            conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False
    
    @staticmethod
    def get_by_username(conn: sqlite3.Connection, username: str) -> Optional[Dict[str, Any]]:
        """Get customer by username."""
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM customers WHERE username = ?", (username,))
        row = cursor.fetchone()
        if row:
            return dict(row)
        return None
    
    @staticmethod
    def get_all(conn: sqlite3.Connection) -> pd.DataFrame:
        """Get all customers as DataFrame."""
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM customers")
        data = cursor.fetchall()
        if data:
            return pd.DataFrame(data, columns=['id', 'username', 'password', 'email'])
        return pd.DataFrame(columns=['id', 'username', 'password', 'email'])
    
    @staticmethod
    def exists(conn: sqlite3.Connection, username: str) -> bool:
        """Check if customer exists."""
        cursor = conn.cursor()
        cursor.execute("SELECT 1 FROM customers WHERE username = ?", (username,))
        return cursor.fetchone() is not None


class CRUDProduct:
    """CRUD operations for products."""
    
    @staticmethod
    def create(conn: sqlite3.Connection, name: str, price: str, description: str) -> Optional[int]:
        """Create a new product."""
        try:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO products (name, price, description) VALUES (?, ?, ?)",
                (name, price, description)
            )
            conn.commit()
            return cursor.lastrowid
        except sqlite3.Error:
            return None
    
    @staticmethod
    def get_by_id(conn: sqlite3.Connection, product_id: int) -> Optional[Dict[str, Any]]:
        """Get product by ID."""
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM products WHERE id = ?", (product_id,))
        row = cursor.fetchone()
        if row:
            return dict(row)
        return None
    
    @staticmethod
    def get_all(conn: sqlite3.Connection) -> pd.DataFrame:
        """Get all products as DataFrame."""
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM products")
        data = cursor.fetchall()
        if data:
            return pd.DataFrame(data, columns=['id', 'name', 'price', 'description'])
        return pd.DataFrame(columns=['id', 'name', 'price', 'description'])
    
    @staticmethod
    def delete(conn: sqlite3.Connection, product_id: int) -> bool:
        """Delete a product."""
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM products WHERE id = ?", (product_id,))
            conn.commit()
            return cursor.rowcount > 0
        except sqlite3.Error:
            return False
    
    @staticmethod
    def update(conn: sqlite3.Connection, product_id: int, **kwargs) -> bool:
        """Update a product."""
        if not kwargs:
            return False
        
        set_clause = ", ".join([f"{key} = ?" for key in kwargs.keys()])
        values = list(kwargs.values()) + [product_id]
        
        try:
            cursor = conn.cursor()
            cursor.execute(
                f"UPDATE products SET {set_clause} WHERE id = ?",
                values
            )
            conn.commit()
            return cursor.rowcount > 0
        except sqlite3.Error:
            return False


class CRUDReview:
    """CRUD operations for reviews."""
    
    @staticmethod
    def create(conn: sqlite3.Connection, customer: str, product_name: str, 
               review_type: str, rating: str, review_text: str) -> Optional[int]:
        """Create a new review."""
        try:
            cursor = conn.cursor()
            cursor.execute(
                """INSERT INTO reviews (customer, name, type, rating, review) 
                   VALUES (?, ?, ?, ?, ?)""",
                (customer, product_name, review_type, rating, review_text)
            )
            conn.commit()
            return cursor.lastrowid
        except sqlite3.Error as e:
            print(f"Error creating review: {e}")
            return None
    
    @staticmethod
    def get_all(conn: sqlite3.Connection) -> pd.DataFrame:
        """Get all reviews as DataFrame."""
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM reviews")
        data = cursor.fetchall()
        if data:
            return pd.DataFrame(data, columns=['id', 'customer', 'name', 'type', 'rating', 'review'])
        return pd.DataFrame(columns=['id', 'customer', 'name', 'type', 'rating', 'review'])
    
    @staticmethod
    def get_by_customer(conn: sqlite3.Connection, customer: str) -> pd.DataFrame:
        """Get reviews by customer."""
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM reviews WHERE customer = ?", (customer,))
        data = cursor.fetchall()
        if data:
            return pd.DataFrame(data, columns=['id', 'customer', 'name', 'type', 'rating', 'review'])
        return pd.DataFrame(columns=['id', 'customer', 'name', 'type', 'rating', 'review'])
    
    @staticmethod
    def get_by_product(conn: sqlite3.Connection, product_name: str) -> pd.DataFrame:
        """Get reviews by product name."""
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM reviews WHERE name = ?", (product_name,))
        data = cursor.fetchall()
        if data:
            return pd.DataFrame(data, columns=['id', 'customer', 'name', 'type', 'rating', 'review'])
        return pd.DataFrame(columns=['id', 'customer', 'name', 'type', 'rating', 'review'])
    
    @staticmethod
    def delete(conn: sqlite3.Connection, review_id: int) -> bool:
        """Delete a review."""
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM reviews WHERE id = ?", (review_id,))
            conn.commit()
            return cursor.rowcount > 0
        except sqlite3.Error:
            return False
    
    @staticmethod
    def delete_fake_reviews(conn: sqlite3.Connection) -> int:
        """Delete all fake reviews."""
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM reviews WHERE type = 'Fake'")
            conn.commit()
            return cursor.rowcount
        except sqlite3.Error:
            return 0
    
    @staticmethod
    def get_stats(conn: sqlite3.Connection) -> Dict[str, Any]:
        """Get review statistics."""
        cursor = conn.cursor()
        cursor.execute("""
            SELECT 
                COUNT(*) as total,
                SUM(CASE WHEN type = 'Fake' THEN 1 ELSE 0 END) as fake,
                SUM(CASE WHEN type = 'Genuine' THEN 1 ELSE 0 END) as genuine,
                AVG(CAST(rating AS FLOAT)) as avg_rating
            FROM reviews
        """)
        row = cursor.fetchone()
        if row:
            total = row[0]
            fake = row[1] or 0
            genuine = row[2] or 0
            avg_rating = row[3] or 0.0
            fake_percentage = (fake / total * 100) if total > 0 else 0.0
            
            return {
                "total_reviews": total,
                "fake_reviews": fake,
                "genuine_reviews": genuine,
                "fake_percentage": round(fake_percentage, 2),
                "average_rating": round(avg_rating, 2)
            }
        return {
            "total_reviews": 0,
            "fake_reviews": 0,
            "genuine_reviews": 0,
            "fake_percentage": 0.0,
            "average_rating": 0.0
        }


class CRUDOperations:
    """Aggregated CRUD operations."""
    customers = CRUDCustomer()
    products = CRUDProduct()
    reviews = CRUDReview()


crud = CRUDOperations()

