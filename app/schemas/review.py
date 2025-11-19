"""
Review schemas for request/response validation.
"""
from pydantic import BaseModel, Field
from typing import Optional


class ReviewCreate(BaseModel):
    """Schema for creating a review."""
    product_id: int = Field(..., gt=0)
    review_text: str = Field(..., min_length=10, max_length=1000)


class ReviewResponse(BaseModel):
    """Schema for review response."""
    id: int
    customer: str
    name: str  # Product name
    type: str  # Fake or Genuine
    rating: str
    review: str
    
    class Config:
        from_attributes = True


class ReviewPredictionResponse(BaseModel):
    """Schema for review prediction response."""
    id: int
    product_name: str
    review_text: str
    prediction: str  # Fake or Genuine
    confidence: float
    sentiment_score: float
    rating: float
    message: str


class ReviewList(BaseModel):
    """Schema for review list response."""
    reviews: list[ReviewResponse]
    total: int


class ReviewStats(BaseModel):
    """Schema for review statistics."""
    total_reviews: int
    fake_reviews: int
    genuine_reviews: int
    fake_percentage: float
    average_rating: float

