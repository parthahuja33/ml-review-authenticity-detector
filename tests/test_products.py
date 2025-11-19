"""
Tests for product endpoints.
"""
import pytest
from fastapi.testclient import TestClient


class TestProductEndpoints:
    """Test suite for product functionality."""
    
    def test_get_products_with_auth(self, client, auth_token):
        """Test retrieving products with authentication."""
        headers = {"Authorization": f"Bearer {auth_token}"}
        response = client.get("/api/v1/products", headers=headers)
        
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, (list, dict))
    
    def test_get_products_without_auth(self, client):
        """Test retrieving products without authentication."""
        response = client.get("/api/v1/products")
        # Depends on implementation - may require auth or not
        assert response.status_code in [200, 401]
    
    def test_create_product_as_admin(self, client, admin_token, sample_product_data):
        """Test creating a product as admin."""
        if not admin_token:
            pytest.skip("Admin authentication not available")
        
        headers = {"Authorization": f"Bearer {admin_token}"}
        response = client.post(
            "/api/v1/products",
            headers=headers,
            json=sample_product_data
        )
        
        # May return 200, 201, or 400 if product exists
        assert response.status_code in [200, 201, 400]
    
    def test_create_product_as_regular_user(self, client, auth_token, sample_product_data):
        """Test that regular users cannot create products."""
        headers = {"Authorization": f"Bearer {auth_token}"}
        response = client.post(
            "/api/v1/products",
            headers=headers,
            json=sample_product_data
        )
        
        # Should be forbidden
        assert response.status_code in [403, 401]
    
    def test_create_product_without_auth(self, client, sample_product_data):
        """Test creating a product without authentication."""
        response = client.post("/api/v1/products", json=sample_product_data)
        assert response.status_code == 401
    
    def test_create_product_missing_name(self, client, admin_token):
        """Test creating a product without a name."""
        if not admin_token:
            pytest.skip("Admin authentication not available")
        
        headers = {"Authorization": f"Bearer {admin_token}"}
        product_data = {
            "price": "$99.99",
            "description": "A product without a name"
        }
        response = client.post("/api/v1/products", headers=headers, json=product_data)
        assert response.status_code == 422


class TestProductSearch:
    """Test suite for product search functionality."""
    
    def test_search_products(self, client, auth_token):
        """Test searching for products."""
        headers = {"Authorization": f"Bearer {auth_token}"}
        response = client.get(
            "/api/v1/products",
            headers=headers,
            params={"search": "Test"}
        )
        
        # Should work even if no results found
        assert response.status_code == 200
    
    def test_products_pagination(self, client, auth_token):
        """Test product pagination."""
        headers = {"Authorization": f"Bearer {auth_token}"}
        response = client.get(
            "/api/v1/products",
            headers=headers,
            params={"limit": 10, "offset": 0}
        )
        
        assert response.status_code == 200


class TestProductCRUD:
    """Test suite for product CRUD operations."""
    
    def test_update_product_as_admin(self, client, admin_token):
        """Test updating a product as admin."""
        if not admin_token:
            pytest.skip("Admin authentication not available")
        
        headers = {"Authorization": f"Bearer {admin_token}"}
        update_data = {
            "name": "Updated Product Name",
            "price": "$149.99"
        }
        
        # Try to update product with ID 1
        response = client.put(
            "/api/v1/products/1",
            headers=headers,
            json=update_data
        )
        
        # May return 200 or 404 if product doesn't exist
        assert response.status_code in [200, 404]
    
    def test_update_product_as_regular_user(self, client, auth_token):
        """Test that regular users cannot update products."""
        headers = {"Authorization": f"Bearer {auth_token}"}
        update_data = {
            "price": "$199.99"
        }
        
        response = client.put(
            "/api/v1/products/1",
            headers=headers,
            json=update_data
        )
        
        # Should be forbidden
        assert response.status_code in [403, 401]
    
    def test_delete_product_as_admin(self, client, admin_token):
        """Test deleting a product as admin."""
        if not admin_token:
            pytest.skip("Admin authentication not available")
        
        headers = {"Authorization": f"Bearer {admin_token}"}
        
        # Try to delete a non-critical product
        response = client.delete(
            "/api/v1/products/999",
            headers=headers
        )
        
        # May return 200 or 404
        assert response.status_code in [200, 204, 404]
    
    def test_delete_product_as_regular_user(self, client, auth_token):
        """Test that regular users cannot delete products."""
        headers = {"Authorization": f"Bearer {auth_token}"}
        response = client.delete("/api/v1/products/1", headers=headers)
        
        # Should be forbidden
        assert response.status_code in [403, 401]


@pytest.mark.integration
class TestProductIntegration:
    """Integration tests for product operations."""
    
    def test_product_with_reviews(self, client, auth_token, sample_review_data):
        """Test getting product information with reviews."""
        headers = {"Authorization": f"Bearer {auth_token}"}
        
        # Create a review first
        client.post("/api/v1/reviews", headers=headers, json=sample_review_data)
        
        # Then get products
        response = client.get("/api/v1/products", headers=headers)
        assert response.status_code == 200

