"""
Product routes for managing products.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
import sqlite3

from app.schemas.product import ProductCreate, ProductUpdate, ProductResponse, ProductList
from app.schemas.auth import TokenData
from app.services.product_service import product_service
from app.db.database import get_db
from app.api.dependencies import get_current_user, get_current_admin

router = APIRouter(prefix="/products", tags=["Products"])


@router.post("", response_model=dict, status_code=status.HTTP_201_CREATED)
async def create_product(
    product_data: ProductCreate,
    conn: sqlite3.Connection = Depends(get_db),
    admin: TokenData = Depends(get_current_admin)
):
    """
    Create a new product (Admin only).
    
    - **name**: Product name
    - **price**: Product price
    - **description**: Product description
    """
    product_id = product_service.create_product(conn, product_data)
    
    if product_id is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to create product"
        )
    
    return {
        "message": "Product created successfully",
        "product_id": product_id
    }


@router.get("", response_model=ProductList)
async def get_all_products(
    conn: sqlite3.Connection = Depends(get_db),
    current_user: TokenData = Depends(get_current_user)
):
    """
    Get all products.
    
    Returns a list of all available products.
    """
    products = product_service.get_all_products(conn)
    
    return {
        "products": products,
        "total": len(products)
    }


@router.get("/{product_id}", response_model=ProductResponse)
async def get_product(
    product_id: int,
    conn: sqlite3.Connection = Depends(get_db),
    current_user: TokenData = Depends(get_current_user)
):
    """
    Get a specific product by ID.
    """
    product = product_service.get_product(conn, product_id)
    
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    
    return product


@router.put("/{product_id}", response_model=dict)
async def update_product(
    product_id: int,
    product_data: ProductUpdate,
    conn: sqlite3.Connection = Depends(get_db),
    admin: TokenData = Depends(get_current_admin)
):
    """
    Update a product (Admin only).
    """
    success = product_service.update_product(conn, product_id, product_data)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found or no changes made"
        )
    
    return {"message": "Product updated successfully"}


@router.delete("/{product_id}", response_model=dict)
async def delete_product(
    product_id: int,
    conn: sqlite3.Connection = Depends(get_db),
    admin: TokenData = Depends(get_current_admin)
):
    """
    Delete a product (Admin only).
    """
    success = product_service.delete_product(conn, product_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    
    return {"message": "Product deleted successfully"}

