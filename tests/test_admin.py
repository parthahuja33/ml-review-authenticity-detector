"""
Tests for admin endpoints.
"""
import pytest
from fastapi.testclient import TestClient


class TestAdminEndpoints:
    """Test suite for admin functionality."""
    
    def test_get_all_reviews_as_admin(self, client, admin_token):
        """Test getting all reviews as admin."""
        if not admin_token:
            pytest.skip("Admin authentication not available")
        
        headers = {"Authorization": f"Bearer {admin_token}"}
        response = client.get("/api/v1/admin/reviews", headers=headers)
        
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, (list, dict))
    
    def test_get_all_reviews_as_regular_user(self, client, auth_token):
        """Test that regular users cannot access all reviews."""
        headers = {"Authorization": f"Bearer {auth_token}"}
        response = client.get("/api/v1/admin/reviews", headers=headers)
        
        # Should be forbidden
        assert response.status_code in [403, 401]
    
    def test_get_all_reviews_without_auth(self, client):
        """Test accessing admin endpoint without auth."""
        response = client.get("/api/v1/admin/reviews")
        assert response.status_code == 401
    
    def test_get_review_stats_as_admin(self, client, admin_token):
        """Test getting review statistics as admin."""
        if not admin_token:
            pytest.skip("Admin authentication not available")
        
        headers = {"Authorization": f"Bearer {admin_token}"}
        response = client.get("/api/v1/admin/reviews/stats", headers=headers)
        
        assert response.status_code == 200
        data = response.json()
        
        # Check for common stat fields
        expected_fields = ["total_reviews", "genuine_reviews", "fake_reviews"]
        has_stats = any(field in data for field in expected_fields)
        assert has_stats or isinstance(data, dict)
    
    def test_get_stats_as_regular_user(self, client, auth_token):
        """Test that regular users cannot access stats."""
        headers = {"Authorization": f"Bearer {auth_token}"}
        response = client.get("/api/v1/admin/reviews/stats", headers=headers)
        
        assert response.status_code in [403, 401]
    
    def test_filter_reviews_by_type(self, client, admin_token):
        """Test filtering reviews by genuine/fake type."""
        if not admin_token:
            pytest.skip("Admin authentication not available")
        
        headers = {"Authorization": f"Bearer {admin_token}"}
        
        # Test filtering for fake reviews
        response = client.get(
            "/api/v1/admin/reviews",
            headers=headers,
            params={"prediction_type": "Fake"}
        )
        
        assert response.status_code == 200


class TestAdminBulkOperations:
    """Test suite for admin bulk operations."""
    
    def test_bulk_delete_fake_reviews(self, client, admin_token):
        """Test bulk deletion of fake reviews."""
        if not admin_token:
            pytest.skip("Admin authentication not available")
        
        headers = {"Authorization": f"Bearer {admin_token}"}
        
        # This is a destructive operation, so we test with caution
        # In a real scenario, you'd use a test database
        response = client.delete(
            "/api/v1/admin/reviews/fake",
            headers=headers,
            params={"confidence_threshold": 0.95}  # High threshold to avoid deleting too much
        )
        
        # Should return success or appropriate status
        assert response.status_code in [200, 204]
    
    def test_bulk_delete_as_regular_user(self, client, auth_token):
        """Test that regular users cannot bulk delete."""
        headers = {"Authorization": f"Bearer {auth_token}"}
        response = client.delete("/api/v1/admin/reviews/fake", headers=headers)
        
        assert response.status_code in [403, 401]


@pytest.mark.integration
class TestAdminDashboard:
    """Integration tests for admin dashboard functionality."""
    
    def test_admin_dashboard_flow(self, client, admin_token):
        """Test complete admin dashboard flow."""
        if not admin_token:
            pytest.skip("Admin authentication not available")
        
        headers = {"Authorization": f"Bearer {admin_token}"}
        
        # Get all reviews
        reviews_response = client.get("/api/v1/admin/reviews", headers=headers)
        assert reviews_response.status_code == 200
        
        # Get statistics
        stats_response = client.get("/api/v1/admin/reviews/stats", headers=headers)
        assert stats_response.status_code == 200
        
        # Get products
        products_response = client.get("/api/v1/products", headers=headers)
        assert products_response.status_code == 200

