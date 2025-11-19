"""
Admin routes for managing reviews and statistics.
"""
from fastapi import APIRouter, Depends, HTTPException, status
import sqlite3

from app.schemas.review import ReviewList, ReviewStats
from app.schemas.auth import TokenData
from app.services.review_service import review_service
from app.db.database import get_db
from app.api.dependencies import get_current_admin

router = APIRouter(prefix="/admin", tags=["Admin"])


@router.get("/reviews", response_model=ReviewList)
async def get_all_reviews(
    conn: sqlite3.Connection = Depends(get_db),
    admin: TokenData = Depends(get_current_admin)
):
    """
    Get all reviews in the system (Admin only).
    """
    reviews = review_service.get_all_reviews(conn)
    
    return {
        "reviews": reviews,
        "total": len(reviews)
    }


@router.get("/reviews/stats", response_model=ReviewStats)
async def get_review_statistics(
    conn: sqlite3.Connection = Depends(get_db),
    admin: TokenData = Depends(get_current_admin)
):
    """
    Get statistics about reviews (Admin only).
    
    Returns:
    - Total number of reviews
    - Number of fake reviews
    - Number of genuine reviews
    - Percentage of fake reviews
    - Average rating
    """
    stats = review_service.get_review_stats(conn)
    return stats


@router.delete("/reviews/fake", response_model=dict)
async def delete_all_fake_reviews(
    conn: sqlite3.Connection = Depends(get_db),
    admin: TokenData = Depends(get_current_admin)
):
    """
    Delete all fake reviews from the system (Admin only).
    
    This is useful for cleaning up the database by removing
    all reviews that were classified as fake.
    """
    count = review_service.delete_fake_reviews(conn)
    
    return {
        "message": f"Successfully deleted {count} fake review(s)",
        "deleted_count": count
    }

