"""
Authentication routes for user and admin login/signup.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from datetime import timedelta
import sqlite3

from app.schemas.auth import UserSignup, UserLogin, AdminLogin, Token, UserResponse
from app.services.auth_service import auth_service
from app.core.security import create_access_token, ACCESS_TOKEN_EXPIRE_MINUTES
from app.db.database import get_db

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/signup", response_model=dict, status_code=status.HTTP_201_CREATED)
async def signup(user_data: UserSignup, conn: sqlite3.Connection = Depends(get_db)):
    """
    Register a new user account.
    
    - **username**: Unique username (3-20 characters)
    - **password**: Password (6-20 characters)
    - **email**: Valid email address
    """
    success = auth_service.signup_user(conn, user_data)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already exists"
        )
    
    return {
        "message": "User registered successfully",
        "username": user_data.username
    }


@router.post("/login", response_model=Token)
async def login(login_data: UserLogin, conn: sqlite3.Connection = Depends(get_db)):
    """
    Authenticate a user and return JWT token.
    
    - **username**: Username
    - **password**: Password
    """
    user = auth_service.login_user(conn, login_data)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Create access token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user['username'], "is_admin": False},
        expires_delta=access_token_expires
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


@router.post("/admin/login", response_model=Token)
async def admin_login(login_data: AdminLogin):
    """
    Authenticate an admin user and return JWT token.
    
    - **username**: Admin username
    - **password**: Admin password
    """
    if not auth_service.login_admin(login_data.username, login_data.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect admin credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Create access token with admin flag
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": login_data.username, "is_admin": True},
        expires_delta=access_token_expires
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

