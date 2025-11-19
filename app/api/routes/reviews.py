"""
Review routes for managing and predicting reviews.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
import sqlite3

from app.schemas.review import (
    ReviewCreate, ReviewResponse, ReviewPredictionResponse, 
    ReviewList, ReviewStats
)
from app.schemas.auth import TokenData
from app.services.review_service import review_service
from app.db.database import get_db
from app.api.dependencies import get_current_user

router = APIRouter(prefix="/reviews", tags=["Reviews"])


@router.post("", response_model=ReviewPredictionResponse, status_code=status.HTTP_201_CREATED)
async def create_review(
    review_data: ReviewCreate,
    conn: sqlite3.Connection = Depends(get_db),
    current_user: TokenData = Depends(get_current_user)
):
    """
    Create a new review with fake detection and sentiment analysis.
    
    - **product_id**: ID of the product being reviewed
    - **review_text**: Review content (10-1000 characters)
    
    The system will automatically:
    - Detect if the review is fake or genuine
    - Analyze sentiment
    - Calculate a rating
    """
    result = review_service.create_review_with_prediction(
        conn, current_user.username, review_data
    )
    
    if result is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to create review. Product may not exist."
        )
    
    return result


@router.get("/my-reviews", response_model=ReviewList)
async def get_my_reviews(
    conn: sqlite3.Connection = Depends(get_db),
    current_user: TokenData = Depends(get_current_user)
):
    """
    Get all reviews created by the current user.
    """
    reviews = review_service.get_user_reviews(conn, current_user.username)
    
    return {
        "reviews": reviews,
        "total": len(reviews)
    }


@router.get("/product/{product_name}", response_model=ReviewList)
async def get_product_reviews(
    product_name: str,
    conn: sqlite3.Connection = Depends(get_db),
    current_user: TokenData = Depends(get_current_user)
):
    """
    Get all reviews for a specific product.
    """
    reviews = review_service.get_product_reviews(conn, product_name)
    
    return {
        "reviews": reviews,
        "total": len(reviews)
    }


@router.delete("/{review_id}", response_model=dict)
async def delete_review(
    review_id: int,
    conn: sqlite3.Connection = Depends(get_db),
    current_user: TokenData = Depends(get_current_user)
):
    """
    Delete a review (only your own reviews).
    """
    success = review_service.delete_review(conn, review_id, current_user.username)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Review not found or you don't have permission to delete it"
        )
    
    return {"message": "Review deleted successfully"}

