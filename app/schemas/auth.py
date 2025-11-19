"""
Authentication schemas for request/response validation.
"""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional


class UserSignup(BaseModel):
    """Schema for user signup."""
    username: str = Field(..., min_length=3, max_length=20)
    password: str = Field(..., min_length=6, max_length=20)
    email: EmailStr


class UserLogin(BaseModel):
    """Schema for user login."""
    username: str = Field(..., min_length=3, max_length=20)
    password: str = Field(..., min_length=6, max_length=20)


class AdminLogin(BaseModel):
    """Schema for admin login."""
    username: str
    password: str


class Token(BaseModel):
    """Schema for JWT token response."""
    access_token: str
    token_type: str


class TokenData(BaseModel):
    """Schema for JWT token data."""
    username: Optional[str] = None
    is_admin: bool = False


class UserResponse(BaseModel):
    """Schema for user response."""
    id: int
    username: str
    email: str
    
    class Config:
        from_attributes = True

