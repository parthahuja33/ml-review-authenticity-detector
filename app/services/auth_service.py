"""
Authentication service for handling user and admin authentication.
"""
from typing import Optional
import sqlite3
from app.core.security import verify_password, get_password_hash
from app.db.crud import crud
from app.schemas.auth import UserSignup, UserLogin, Token
from app.core.config import settings


class AuthService:
    """Service for authentication operations."""
    
    @staticmethod
    def signup_user(conn: sqlite3.Connection, user_data: UserSignup) -> bool:
        """
        Register a new user.
        
        Args:
            conn: Database connection
            user_data: User signup data
            
        Returns:
            True if signup successful, False otherwise
        """
        # Check if username already exists
        if crud.customers.exists(conn, user_data.username):
            return False
        
        # Hash password
        hashed_password = get_password_hash(user_data.password)
        
        # Create user
        return crud.customers.create(
            conn=conn,
            username=user_data.username,
            password=hashed_password,
            email=user_data.email
        )
    
    @staticmethod
    def login_user(conn: sqlite3.Connection, login_data: UserLogin) -> Optional[dict]:
        """
        Authenticate a user.
        
        Args:
            conn: Database connection
            login_data: User login data
            
        Returns:
            User data if authentication successful, None otherwise
        """
        # Get user from database
        user = crud.customers.get_by_username(conn, login_data.username)
        
        if not user:
            return None
        
        # Verify password
        if not verify_password(login_data.password, user['password']):
            return None
        
        return {
            "id": user['id'],
            "username": user['username'],
            "email": user['email']
        }
    
    @staticmethod
    def login_admin(username: str, password: str) -> bool:
        """
        Authenticate an admin user.
        
        Args:
            username: Admin username
            password: Admin password
            
        Returns:
            True if authentication successful, False otherwise
        """
        return (
            username == settings.ADMIN_USERNAME and 
            password == settings.ADMIN_PASSWORD
        )


auth_service = AuthService()

