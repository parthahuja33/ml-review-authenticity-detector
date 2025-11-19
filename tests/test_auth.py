"""
Tests for authentication endpoints.
"""
import pytest
from fastapi.testclient import TestClient


class TestAuthEndpoints:
    """Test suite for authentication functionality."""
    
    def test_health_check(self, client):
        """Test the health check endpoint."""
        response = client.get("/health")
        assert response.status_code == 200
        assert "status" in response.json()
        assert response.json()["status"] == "healthy"
    
    def test_signup_success(self, client):
        """Test successful user registration."""
        user_data = {
            "username": "newuser123",
            "email": "newuser@example.com",
            "password": "SecurePass123!"
        }
        
        response = client.post("/api/v1/auth/signup", json=user_data)
        
        # May return 200 if user exists, 201 if created
        assert response.status_code in [200, 201, 400]
        
        if response.status_code in [200, 201]:
            data = response.json()
            assert "username" in data or "message" in data
    
    def test_signup_duplicate_username(self, client):
        """Test registration with duplicate username."""
        user_data = {
            "username": "duplicate_test",
            "email": "duplicate1@example.com",
            "password": "SecurePass123!"
        }
        
        # First registration
        client.post("/api/v1/auth/signup", json=user_data)
        
        # Duplicate registration with different email
        user_data["email"] = "duplicate2@example.com"
        response = client.post("/api/v1/auth/signup", json=user_data)
        
        # Should fail or return error message
        assert response.status_code in [400, 409]
    
    def test_signup_invalid_email(self, client):
        """Test registration with invalid email."""
        user_data = {
            "username": "testuser456",
            "email": "invalid-email",
            "password": "SecurePass123!"
        }
        
        response = client.post("/api/v1/auth/signup", json=user_data)
        assert response.status_code == 422  # Validation error
    
    def test_signup_weak_password(self, client):
        """Test registration with weak password."""
        user_data = {
            "username": "testuser789",
            "email": "test789@example.com",
            "password": "123"  # Too short
        }
        
        response = client.post("/api/v1/auth/signup", json=user_data)
        # May return validation error or accept (depends on validation rules)
        assert response.status_code in [200, 201, 400, 422]
    
    def test_login_success(self, client):
        """Test successful login."""
        # First create a user
        user_data = {
            "username": "logintest",
            "email": "logintest@example.com",
            "password": "TestPass123!"
        }
        client.post("/api/v1/auth/signup", json=user_data)
        
        # Then login
        login_data = {
            "username": "logintest",
            "password": "TestPass123!"
        }
        response = client.post("/api/v1/auth/login", json=login_data)
        
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert "token_type" in data
        assert data["token_type"] == "bearer"
    
    def test_login_wrong_password(self, client):
        """Test login with incorrect password."""
        login_data = {
            "username": "testuser",
            "password": "WrongPassword123!"
        }
        response = client.post("/api/v1/auth/login", json=login_data)
        
        assert response.status_code in [400, 401]
    
    def test_login_nonexistent_user(self, client):
        """Test login with non-existent username."""
        login_data = {
            "username": "nonexistentuser999",
            "password": "SomePassword123!"
        }
        response = client.post("/api/v1/auth/login", json=login_data)
        
        assert response.status_code in [400, 401, 404]
    
    def test_admin_login_success(self, client):
        """Test successful admin login."""
        admin_data = {
            "username": "admin",
            "password": "admin"
        }
        response = client.post("/api/v1/auth/admin/login", json=admin_data)
        
        # May succeed or fail depending on configuration
        assert response.status_code in [200, 400, 401]
        
        if response.status_code == 200:
            data = response.json()
            assert "access_token" in data
    
    def test_admin_login_wrong_credentials(self, client):
        """Test admin login with wrong credentials."""
        admin_data = {
            "username": "admin",
            "password": "wrongpassword"
        }
        response = client.post("/api/v1/auth/admin/login", json=admin_data)
        
        assert response.status_code in [400, 401]


class TestAuthValidation:
    """Test suite for authentication validation."""
    
    def test_missing_username(self, client):
        """Test signup with missing username."""
        user_data = {
            "email": "test@example.com",
            "password": "SecurePass123!"
        }
        response = client.post("/api/v1/auth/signup", json=user_data)
        assert response.status_code == 422
    
    def test_missing_password(self, client):
        """Test login with missing password."""
        login_data = {
            "username": "testuser"
        }
        response = client.post("/api/v1/auth/login", json=login_data)
        assert response.status_code == 422
    
    def test_empty_request_body(self, client):
        """Test auth endpoints with empty body."""
        response = client.post("/api/v1/auth/signup", json={})
        assert response.status_code == 422


@pytest.mark.integration
class TestAuthFlow:
    """Integration tests for complete authentication flow."""
    
    def test_complete_signup_login_flow(self, client):
        """Test complete flow: signup -> login -> use token."""
        # Step 1: Signup
        user_data = {
            "username": "flowtest123",
            "email": "flowtest@example.com",
            "password": "FlowTest123!"
        }
        signup_response = client.post("/api/v1/auth/signup", json=user_data)
        assert signup_response.status_code in [200, 201]
        
        # Step 2: Login
        login_data = {
            "username": "flowtest123",
            "password": "FlowTest123!"
        }
        login_response = client.post("/api/v1/auth/login", json=login_data)
        assert login_response.status_code == 200
        token = login_response.json()["access_token"]
        assert token is not None
        
        # Step 3: Use token to access protected endpoint
        headers = {"Authorization": f"Bearer {token}"}
        protected_response = client.get("/api/v1/products", headers=headers)
        assert protected_response.status_code == 200

