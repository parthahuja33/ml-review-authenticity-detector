"""
Review service for handling review operations and predictions.
"""
from typing import Optional, List, Dict, Any
import sqlite3
import pandas as pd
from app.db.crud import crud
from app.ml.model import get_detector
from app.schemas.review import ReviewCreate, ReviewResponse


class ReviewService:
    """Service for review operations."""
    
    @staticmethod
    def create_review_with_prediction(
        conn: sqlite3.Connection, 
        username: str,
        review_data: ReviewCreate
    ) -> Optional[Dict[str, Any]]:
        """
        Create a review with fake detection and sentiment analysis.
        
        Args:
            conn: Database connection
            username: Username of the reviewer
            review_data: Review data
            
        Returns:
            Dictionary with review details and prediction results
        """
        # Get product details
        product = crud.products.get_by_id(conn, review_data.product_id)
        if not product:
            return None
        
        # Get ML detector
        detector = get_detector()
        
        # Predict fake/genuine and analyze sentiment
        result = detector.predict_with_sentiment(review_data.review_text)
        
        # Save review to database
        review_id = crud.reviews.create(
            conn=conn,
            customer=username,
            product_name=product['name'],
            review_type=result['prediction'],
            rating=str(result['rating']),
            review_text=review_data.review_text
        )
        
        if review_id is None:
            return None
        
        return {
            "id": review_id,
            "product_name": product['name'],
            "review_text": review_data.review_text,
            "prediction": result['prediction'],
            "confidence": result['confidence'],
            "sentiment_score": result['sentiment_polarity'],
            "rating": result['rating'],
            "message": f"Review classified as {result['prediction']} with {result['confidence']:.2%} confidence"
        }
    
    @staticmethod
    def get_all_reviews(conn: sqlite3.Connection) -> List[dict]:
        """
        Get all reviews.
        
        Args:
            conn: Database connection
            
        Returns:
            List of all reviews
        """
        df = crud.reviews.get_all(conn)
        if df.empty:
            return []
        return df.to_dict('records')
    
    @staticmethod
    def get_user_reviews(conn: sqlite3.Connection, username: str) -> List[dict]:
        """
        Get reviews by a specific user.
        
        Args:
            conn: Database connection
            username: Username
            
        Returns:
            List of user's reviews
        """
        df = crud.reviews.get_by_customer(conn, username)
        if df.empty:
            return []
        return df.to_dict('records')
    
    @staticmethod
    def get_product_reviews(conn: sqlite3.Connection, product_name: str) -> List[dict]:
        """
        Get reviews for a specific product.
        
        Args:
            conn: Database connection
            product_name: Product name
            
        Returns:
            List of product reviews
        """
        df = crud.reviews.get_by_product(conn, product_name)
        if df.empty:
            return []
        return df.to_dict('records')
    
    @staticmethod
    def delete_review(conn: sqlite3.Connection, review_id: int, username: str) -> bool:
        """
        Delete a review (only if it belongs to the user).
        
        Args:
            conn: Database connection
            review_id: Review ID
            username: Username of requester
            
        Returns:
            True if deleted successfully, False otherwise
        """
        # Verify the review belongs to the user
        user_reviews = crud.reviews.get_by_customer(conn, username)
        if user_reviews.empty or review_id not in user_reviews['id'].values:
            return False
        
        return crud.reviews.delete(conn, review_id)
    
    @staticmethod
    def delete_fake_reviews(conn: sqlite3.Connection) -> int:
        """
        Delete all fake reviews (admin only).
        
        Args:
            conn: Database connection
            
        Returns:
            Number of reviews deleted
        """
        return crud.reviews.delete_fake_reviews(conn)
    
    @staticmethod
    def get_review_stats(conn: sqlite3.Connection) -> Dict[str, Any]:
        """
        Get statistics about reviews.
        
        Args:
            conn: Database connection
            
        Returns:
            Dictionary with review statistics
        """
        return crud.reviews.get_stats(conn)


review_service = ReviewService()

