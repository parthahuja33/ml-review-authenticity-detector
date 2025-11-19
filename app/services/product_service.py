"""
Product service for handling product operations.
"""
from typing import Optional, List
import sqlite3
import pandas as pd
from app.db.crud import crud
from app.schemas.product import ProductCreate, ProductUpdate, ProductResponse


class ProductService:
    """Service for product operations."""
    
    @staticmethod
    def create_product(conn: sqlite3.Connection, product_data: ProductCreate) -> Optional[int]:
        """
        Create a new product.
        
        Args:
            conn: Database connection
            product_data: Product creation data
            
        Returns:
            Product ID if created successfully, None otherwise
        """
        return crud.products.create(
            conn=conn,
            name=product_data.name,
            price=product_data.price,
            description=product_data.description
        )
    
    @staticmethod
    def get_product(conn: sqlite3.Connection, product_id: int) -> Optional[dict]:
        """
        Get a product by ID.
        
        Args:
            conn: Database connection
            product_id: Product ID
            
        Returns:
            Product data if found, None otherwise
        """
        return crud.products.get_by_id(conn, product_id)
    
    @staticmethod
    def get_all_products(conn: sqlite3.Connection) -> List[dict]:
        """
        Get all products.
        
        Args:
            conn: Database connection
            
        Returns:
            List of products
        """
        df = crud.products.get_all(conn)
        if df.empty:
            return []
        return df.to_dict('records')
    
    @staticmethod
    def update_product(conn: sqlite3.Connection, product_id: int, 
                      product_data: ProductUpdate) -> bool:
        """
        Update a product.
        
        Args:
            conn: Database connection
            product_id: Product ID
            product_data: Updated product data
            
        Returns:
            True if updated successfully, False otherwise
        """
        # Only include fields that are not None
        update_data = product_data.model_dump(exclude_unset=True)
        if not update_data:
            return False
        
        return crud.products.update(conn, product_id, **update_data)
    
    @staticmethod
    def delete_product(conn: sqlite3.Connection, product_id: int) -> bool:
        """
        Delete a product.
        
        Args:
            conn: Database connection
            product_id: Product ID
            
        Returns:
            True if deleted successfully, False otherwise
        """
        return crud.products.delete(conn, product_id)


product_service = ProductService()

