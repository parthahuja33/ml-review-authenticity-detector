"""
Product schemas for request/response validation.
"""
from pydantic import BaseModel, Field
from typing import Optional


class ProductCreate(BaseModel):
    """Schema for creating a product."""
    name: str = Field(..., min_length=1, max_length=100)
    price: str = Field(..., min_length=1, max_length=20)
    description: str = Field(..., min_length=1, max_length=500)


class ProductUpdate(BaseModel):
    """Schema for updating a product."""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    price: Optional[str] = Field(None, min_length=1, max_length=20)
    description: Optional[str] = Field(None, min_length=1, max_length=500)


class ProductResponse(BaseModel):
    """Schema for product response."""
    id: int
    name: str
    price: str
    description: str
    
    class Config:
        from_attributes = True


class ProductList(BaseModel):
    """Schema for product list response."""
    products: list[ProductResponse]
    total: int

