"""
Pytest configuration and shared fixtures.
"""
import pytest
from fastapi.testclient import TestClient
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.main import app


@pytest.fixture(scope="module")
def client():
    """
    Create a test client for the FastAPI application.
    
    Yields:
        TestClient: FastAPI test client
    """
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture(scope="module")
def auth_token(client):
    """
    Create a test user and return authentication token.
    
    Args:
        client: FastAPI test client
        
    Returns:
        str: JWT authentication token
    """
    # Register test user
    user_data = {
        "username": "testuser",
        "email": "test@example.com",
        "password": "TestPass123!"
    }
    
    # Try to register (may already exist)
    client.post("/api/v1/auth/signup", json=user_data)
    
    # Login to get token
    login_data = {
        "username": user_data["username"],
        "password": user_data["password"]
    }
    response = client.post("/api/v1/auth/login", json=login_data)
    
    if response.status_code == 200:
        return response.json()["access_token"]
    else:
        # If user already exists with different password, use known credentials
        pytest.skip("Could not authenticate test user")


@pytest.fixture(scope="module")
def admin_token(client):
    """
    Get admin authentication token.
    
    Args:
        client: FastAPI test client
        
    Returns:
        str: JWT authentication token for admin
    """
    admin_data = {
        "username": "admin",
        "password": "admin"  # Default admin password
    }
    
    response = client.post("/api/v1/auth/admin/login", json=admin_data)
    
    if response.status_code == 200:
        return response.json()["access_token"]
    else:
        pytest.skip("Could not authenticate admin user")


@pytest.fixture
def sample_review_data():
    """
    Sample review data for testing.
    
    Returns:
        dict: Review data
    """
    return {
        "product_id": 1,
        "review_text": "This is an amazing product! Highly recommend it to everyone. Great quality and fast shipping."
    }


@pytest.fixture
def sample_product_data():
    """
    Sample product data for testing.
    
    Returns:
        dict: Product data
    """
    return {
        "name": "Test Product",
        "price": "$99.99",
        "description": "A test product for automated testing"
    }


@pytest.fixture
def fake_review_data():
    """
    Sample fake-looking review data.
    
    Returns:
        dict: Fake review data
    """
    return {
        "product_id": 1,
        "review_text": "Best product ever!!!!! Amazing!!!! Buy now!!!! 5 stars!!!!!"
    }


@pytest.fixture
def genuine_review_data():
    """
    Sample genuine-looking review data.
    
    Returns:
        dict: Genuine review data
    """
    return {
        "product_id": 1,
        "review_text": "I purchased this product last month and have been using it regularly. The build quality is good and it works as described. Delivery was prompt. Overall, I'm satisfied with this purchase."
    }

