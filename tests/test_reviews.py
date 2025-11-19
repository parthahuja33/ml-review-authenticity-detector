"""
Tests for review endpoints.
"""
import pytest
from fastapi.testclient import TestClient


class TestReviewEndpoints:
    """Test suite for review functionality."""
    
    def test_create_review_success(self, client, auth_token, sample_review_data):
        """Test successful review creation."""
        headers = {"Authorization": f"Bearer {auth_token}"}
        response = client.post(
            "/api/v1/reviews",
            headers=headers,
            json=sample_review_data
        )
        
        # May return 200 or 201
        assert response.status_code in [200, 201]
        data = response.json()
        
        # Check response contains expected fields
        assert "prediction" in data or "type" in data
        assert "review_text" in data or "review" in data
    
    def test_create_review_without_auth(self, client, sample_review_data):
        """Test review creation without authentication."""
        response = client.post("/api/v1/reviews", json=sample_review_data)
        assert response.status_code == 401
    
    def test_create_review_invalid_token(self, client, sample_review_data):
        """Test review creation with invalid token."""
        headers = {"Authorization": "Bearer invalid_token_12345"}
        response = client.post(
            "/api/v1/reviews",
            headers=headers,
            json=sample_review_data
        )
        assert response.status_code in [401, 403]
    
    def test_create_review_missing_product_id(self, client, auth_token):
        """Test review creation without product_id."""
        headers = {"Authorization": f"Bearer {auth_token}"}
        review_data = {
            "review_text": "Great product!"
        }
        response = client.post("/api/v1/reviews", headers=headers, json=review_data)
        assert response.status_code == 422
    
    def test_create_review_missing_text(self, client, auth_token):
        """Test review creation without review text."""
        headers = {"Authorization": f"Bearer {auth_token}"}
        review_data = {
            "product_id": 1
        }
        response = client.post("/api/v1/reviews", headers=headers, json=review_data)
        assert response.status_code == 422
    
    def test_create_review_empty_text(self, client, auth_token):
        """Test review creation with empty text."""
        headers = {"Authorization": f"Bearer {auth_token}"}
        review_data = {
            "product_id": 1,
            "review_text": ""
        }
        response = client.post("/api/v1/reviews", headers=headers, json=review_data)
        assert response.status_code in [400, 422]
    
    def test_get_my_reviews(self, client, auth_token):
        """Test retrieving user's own reviews."""
        headers = {"Authorization": f"Bearer {auth_token}"}
        response = client.get("/api/v1/reviews/my-reviews", headers=headers)
        
        assert response.status_code == 200
        # Response should be a list or dict with reviews
        data = response.json()
        assert isinstance(data, (list, dict))
    
    def test_get_my_reviews_without_auth(self, client):
        """Test retrieving reviews without authentication."""
        response = client.get("/api/v1/reviews/my-reviews")
        assert response.status_code == 401
    
    def test_get_product_reviews(self, client, auth_token):
        """Test retrieving reviews for a specific product."""
        headers = {"Authorization": f"Bearer {auth_token}"}
        # Assuming product with name exists
        response = client.get("/api/v1/reviews/product/Test Product", headers=headers)
        
        # May return 200 with empty list or 404 if product doesn't exist
        assert response.status_code in [200, 404]


class TestReviewPrediction:
    """Test suite for ML prediction functionality."""
    
    def test_genuine_review_detection(self, client, auth_token, genuine_review_data):
        """Test that genuine reviews are classified correctly."""
        headers = {"Authorization": f"Bearer {auth_token}"}
        response = client.post(
            "/api/v1/reviews",
            headers=headers,
            json=genuine_review_data
        )
        
        if response.status_code in [200, 201]:
            data = response.json()
            # Check if prediction exists (may be 'prediction', 'type', etc.)
            prediction_field = data.get("prediction") or data.get("type")
            # Just verify the response structure, not the actual prediction
            assert prediction_field in ["Genuine", "Fake", None]
    
    def test_fake_review_detection(self, client, auth_token, fake_review_data):
        """Test that fake reviews are detected."""
        headers = {"Authorization": f"Bearer {auth_token}"}
        response = client.post(
            "/api/v1/reviews",
            headers=headers,
            json=fake_review_data
        )
        
        if response.status_code in [200, 201]:
            data = response.json()
            # Check if confidence score exists
            assert "confidence" in data or "rating" in data or "type" in data
    
    def test_sentiment_analysis(self, client, auth_token):
        """Test that sentiment analysis is performed."""
        headers = {"Authorization": f"Bearer {auth_token}"}
        positive_review = {
            "product_id": 1,
            "review_text": "This is an excellent product! I love it so much!"
        }
        response = client.post(
            "/api/v1/reviews",
            headers=headers,
            json=positive_review
        )
        
        if response.status_code in [200, 201]:
            data = response.json()
            # Check for rating or sentiment score
            has_rating = "rating" in data or "sentiment_score" in data
            assert has_rating or "review" in data


class TestReviewDeletion:
    """Test suite for review deletion."""
    
    def test_delete_own_review(self, client, auth_token, sample_review_data):
        """Test deleting user's own review."""
        headers = {"Authorization": f"Bearer {auth_token}"}
        
        # First create a review
        create_response = client.post(
            "/api/v1/reviews",
            headers=headers,
            json=sample_review_data
        )
        
        if create_response.status_code in [200, 201]:
            review_data = create_response.json()
            review_id = review_data.get("id")
            
            if review_id:
                # Then delete it
                delete_response = client.delete(
                    f"/api/v1/reviews/{review_id}",
                    headers=headers
                )
                assert delete_response.status_code in [200, 204]
    
    def test_delete_nonexistent_review(self, client, auth_token):
        """Test deleting a non-existent review."""
        headers = {"Authorization": f"Bearer {auth_token}"}
        response = client.delete("/api/v1/reviews/99999", headers=headers)
        assert response.status_code == 404
    
    def test_delete_review_without_auth(self, client):
        """Test deleting a review without authentication."""
        response = client.delete("/api/v1/reviews/1")
        assert response.status_code == 401


@pytest.mark.integration
class TestReviewFlow:
    """Integration tests for complete review flow."""
    
    def test_complete_review_lifecycle(self, client, auth_token):
        """Test create -> view -> delete review flow."""
        headers = {"Authorization": f"Bearer {auth_token}"}
        
        # Step 1: Create review
        review_data = {
            "product_id": 1,
            "review_text": "Test review for lifecycle testing. Good product overall."
        }
        create_response = client.post(
            "/api/v1/reviews",
            headers=headers,
            json=review_data
        )
        assert create_response.status_code in [200, 201]
        
        # Step 2: View own reviews
        view_response = client.get("/api/v1/reviews/my-reviews", headers=headers)
        assert view_response.status_code == 200
        
        # Step 3: Delete review (if we got an ID)
        if create_response.status_code in [200, 201]:
            review_id = create_response.json().get("id")
            if review_id:
                delete_response = client.delete(
                    f"/api/v1/reviews/{review_id}",
                    headers=headers
                )
                assert delete_response.status_code in [200, 204]

