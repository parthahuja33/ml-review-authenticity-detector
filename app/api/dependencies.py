"""
API dependencies for request handling.
"""
from typing import Optional
from fastapi import Depends, HTTPException, status, Header
from app.core.security import decode_access_token
from app.schemas.auth import TokenData


async def get_current_user(authorization: Optional[str] = Header(None)) -> TokenData:
    """
    Dependency to get the current authenticated user from JWT token.
    
    Args:
        authorization: Authorization header with Bearer token
        
    Returns:
        TokenData with user information
        
    Raises:
        HTTPException: If token is invalid or missing
    """
    if not authorization:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    try:
        scheme, token = authorization.split()
        if scheme.lower() != "bearer":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authentication scheme",
            )
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authorization header format",
        )
    
    payload = decode_access_token(token)
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    username: str = payload.get("sub")
    is_admin: bool = payload.get("is_admin", False)
    
    if username is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
        )
    
    return TokenData(username=username, is_admin=is_admin)


async def get_current_admin(current_user: TokenData = Depends(get_current_user)) -> TokenData:
    """
    Dependency to ensure the current user is an admin.
    
    Args:
        current_user: Current authenticated user
        
    Returns:
        TokenData with admin information
        
    Raises:
        HTTPException: If user is not an admin
    """
    if not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )
    return current_user

