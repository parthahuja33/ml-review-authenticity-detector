# API Documentation

## Overview

The Fake Review Detection API provides a comprehensive set of endpoints for managing products, reviews, and user authentication, with integrated machine learning-powered fake review detection and sentiment analysis.

**Base URL:** `http://localhost:8000/api/v1`

**API Version:** 2.0.0

## Table of Contents

- [Authentication](#authentication)
- [Endpoints](#endpoints)
  - [Auth Endpoints](#auth-endpoints)
  - [Review Endpoints](#review-endpoints)
  - [Product Endpoints](#product-endpoints)
  - [Admin Endpoints](#admin-endpoints)
- [Request/Response Formats](#requestresponse-formats)
- [Error Handling](#error-handling)
- [Rate Limiting](#rate-limiting)

---

## Authentication

The API uses JWT (JSON Web Token) bearer authentication.

### Getting a Token

1. Register a new user account (or use existing credentials)
2. Login to receive an access token
3. Include the token in the Authorization header for all protected endpoints

```http
Authorization: Bearer <your_jwt_token>
```

### Token Expiration

- Access tokens expire after 30 minutes
- Refresh tokens (future feature) will allow seamless re-authentication

---

## Endpoints

### Auth Endpoints

#### Register User

Create a new user account.

```http
POST /api/v1/auth/signup
```

**Request Body:**
```json
{
  "username": "johndoe",
  "email": "john@example.com",
  "password": "SecurePass123!"
}
```

**Response:** `201 Created`
```json
{
  "message": "User created successfully",
  "username": "johndoe"
}
```

**Validation Rules:**
- Username: 3-20 characters, alphanumeric with underscores
- Email: Valid email format
- Password: Minimum 8 characters

---

#### Login

Authenticate and receive JWT token.

```http
POST /api/v1/auth/login
```

**Request Body:**
```json
{
  "username": "johndoe",
  "password": "SecurePass123!"
}
```

**Response:** `200 OK`
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "username": "johndoe"
}
```

---

#### Admin Login

Special login endpoint for administrators.

```http
POST /api/v1/auth/admin/login
```

**Request Body:**
```json
{
  "username": "admin",
  "password": "admin_password"
}
```

**Response:** `200 OK`
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "username": "admin",
  "role": "admin"
}
```

---

### Review Endpoints

All review endpoints require authentication.

#### Create Review

Submit a new product review with automatic fake detection and sentiment analysis.

```http
POST /api/v1/reviews
```

**Headers:**
```
Authorization: Bearer <token>
```

**Request Body:**
```json
{
  "product_id": 1,
  "review_text": "This is an amazing product! Highly recommended for anyone looking for quality."
}
```

**Response:** `201 Created`
```json
{
  "id": 123,
  "product_id": 1,
  "product_name": "Wireless Headphones",
  "customer": "johndoe",
  "review_text": "This is an amazing product! Highly recommended for anyone looking for quality.",
  "prediction": "Genuine",
  "confidence": 0.8754,
  "rating": 8.5,
  "sentiment_score": 0.85,
  "created_at": "2025-11-19T14:30:00Z"
}
```

**ML Processing:**
- Automatic fake/genuine classification
- Confidence score (0-1)
- Sentiment analysis rating (0-10)
- Sentiment polarity score (-1 to 1)

---

#### Get User's Reviews

Retrieve all reviews created by the authenticated user.

```http
GET /api/v1/reviews/my-reviews
```

**Headers:**
```
Authorization: Bearer <token>
```

**Query Parameters:**
- `limit` (optional): Maximum number of reviews (default: 100)
- `offset` (optional): Number of reviews to skip (default: 0)

**Response:** `200 OK`
```json
{
  "reviews": [
    {
      "id": 123,
      "product_name": "Wireless Headphones",
      "review_text": "Great product!",
      "prediction": "Genuine",
      "confidence": 0.8754,
      "rating": 8.5,
      "created_at": "2025-11-19T14:30:00Z"
    }
  ],
  "total": 15,
  "limit": 100,
  "offset": 0
}
```

---

#### Get Product Reviews

Get all reviews for a specific product.

```http
GET /api/v1/reviews/product/{product_name}
```

**Headers:**
```
Authorization: Bearer <token>
```

**Path Parameters:**
- `product_name`: Name of the product

**Response:** `200 OK`
```json
{
  "product_name": "Wireless Headphones",
  "reviews": [
    {
      "id": 123,
      "customer": "johndoe",
      "review_text": "Great product!",
      "prediction": "Genuine",
      "rating": 8.5,
      "created_at": "2025-11-19T14:30:00Z"
    }
  ],
  "total_reviews": 47,
  "average_rating": 7.8,
  "genuine_count": 42,
  "fake_count": 5
}
```

---

#### Delete Review

Delete a specific review (only owner or admin).

```http
DELETE /api/v1/reviews/{review_id}
```

**Headers:**
```
Authorization: Bearer <token>
```

**Path Parameters:**
- `review_id`: ID of the review to delete

**Response:** `200 OK`
```json
{
  "message": "Review deleted successfully"
}
```

---

### Product Endpoints

#### List All Products

Get all available products.

```http
GET /api/v1/products
```

**Headers:**
```
Authorization: Bearer <token>
```

**Query Parameters:**
- `limit` (optional): Maximum number of products (default: 100)
- `offset` (optional): Number of products to skip (default: 0)
- `search` (optional): Search term for product name

**Response:** `200 OK`
```json
{
  "products": [
    {
      "id": 1,
      "name": "Wireless Headphones",
      "price": "$99.99",
      "description": "High-quality wireless headphones with noise cancellation",
      "review_count": 47,
      "average_rating": 7.8
    }
  ],
  "total": 25,
  "limit": 100,
  "offset": 0
}
```

---

#### Create Product (Admin Only)

Add a new product to the database.

```http
POST /api/v1/products
```

**Headers:**
```
Authorization: Bearer <admin_token>
```

**Request Body:**
```json
{
  "name": "Smart Watch",
  "price": "$299.99",
  "description": "Feature-rich smartwatch with health tracking"
}
```

**Response:** `201 Created`
```json
{
  "id": 26,
  "name": "Smart Watch",
  "price": "$299.99",
  "description": "Feature-rich smartwatch with health tracking",
  "created_at": "2025-11-19T14:30:00Z"
}
```

---

#### Update Product (Admin Only)

Update an existing product.

```http
PUT /api/v1/products/{product_id}
```

**Headers:**
```
Authorization: Bearer <admin_token>
```

**Path Parameters:**
- `product_id`: ID of the product to update

**Request Body:** (all fields optional)
```json
{
  "name": "Smart Watch Pro",
  "price": "$349.99",
  "description": "Updated description"
}
```

**Response:** `200 OK`
```json
{
  "id": 26,
  "name": "Smart Watch Pro",
  "price": "$349.99",
  "description": "Updated description",
  "updated_at": "2025-11-19T15:00:00Z"
}
```

---

#### Delete Product (Admin Only)

Remove a product from the database.

```http
DELETE /api/v1/products/{product_id}
```

**Headers:**
```
Authorization: Bearer <admin_token>
```

**Path Parameters:**
- `product_id`: ID of the product to delete

**Response:** `200 OK`
```json
{
  "message": "Product deleted successfully"
}
```

---

### Admin Endpoints

All admin endpoints require admin authentication.

#### Get All Reviews (Admin)

Retrieve all reviews in the system.

```http
GET /api/v1/admin/reviews
```

**Headers:**
```
Authorization: Bearer <admin_token>
```

**Query Parameters:**
- `prediction_type` (optional): Filter by "Genuine" or "Fake"
- `limit` (optional): Maximum number of reviews
- `offset` (optional): Number of reviews to skip

**Response:** `200 OK`
```json
{
  "reviews": [
    {
      "id": 123,
      "customer": "johndoe",
      "product_name": "Wireless Headphones",
      "review_text": "Great product!",
      "prediction": "Genuine",
      "confidence": 0.8754,
      "rating": 8.5,
      "created_at": "2025-11-19T14:30:00Z"
    }
  ],
  "total": 1547,
  "filtered": 1547
}
```

---

#### Get Review Statistics (Admin)

Get comprehensive statistics about reviews.

```http
GET /api/v1/admin/reviews/stats
```

**Headers:**
```
Authorization: Bearer <admin_token>
```

**Response:** `200 OK`
```json
{
  "total_reviews": 1547,
  "genuine_reviews": 1289,
  "fake_reviews": 258,
  "fake_percentage": 16.68,
  "average_confidence": 0.8421,
  "average_rating": 7.3,
  "reviews_by_product": [
    {
      "product_name": "Wireless Headphones",
      "total": 47,
      "genuine": 42,
      "fake": 5
    }
  ],
  "recent_fake_reviews": [
    {
      "id": 256,
      "customer": "suspicious_user",
      "product_name": "Laptop",
      "review_text": "Best product ever!!!",
      "confidence": 0.95,
      "created_at": "2025-11-19T14:00:00Z"
    }
  ]
}
```

---

#### Bulk Delete Fake Reviews (Admin)

Delete all reviews classified as fake.

```http
DELETE /api/v1/admin/reviews/fake
```

**Headers:**
```
Authorization: Bearer <admin_token>
```

**Query Parameters:**
- `confidence_threshold` (optional): Minimum confidence for deletion (default: 0.7)

**Response:** `200 OK`
```json
{
  "message": "Fake reviews deleted successfully",
  "deleted_count": 258,
  "confidence_threshold": 0.7
}
```

---

## Request/Response Formats

### Content Types

- Request: `application/json`
- Response: `application/json`

### Date Formats

All timestamps use ISO 8601 format: `2025-11-19T14:30:00Z`

### Pagination

Paginated endpoints support:
- `limit`: Maximum items per page (default: 100, max: 1000)
- `offset`: Number of items to skip (default: 0)

---

## Error Handling

### Error Response Format

```json
{
  "detail": "Error message describing what went wrong"
}
```

### HTTP Status Codes

| Code | Meaning | Description |
|------|---------|-------------|
| 200 | OK | Request successful |
| 201 | Created | Resource created successfully |
| 400 | Bad Request | Invalid request parameters |
| 401 | Unauthorized | Missing or invalid authentication |
| 403 | Forbidden | Insufficient permissions |
| 404 | Not Found | Resource not found |
| 422 | Unprocessable Entity | Validation error |
| 429 | Too Many Requests | Rate limit exceeded |
| 500 | Internal Server Error | Server error |

### Common Error Scenarios

**Invalid Token:**
```json
{
  "detail": "Could not validate credentials"
}
```

**Resource Not Found:**
```json
{
  "detail": "Product not found"
}
```

**Validation Error:**
```json
{
  "detail": [
    {
      "loc": ["body", "email"],
      "msg": "invalid email format",
      "type": "value_error.email"
    }
  ]
}
```

---

## Rate Limiting

Currently, no rate limiting is enforced. In production deployments, consider implementing:

- **Standard Users:** 100 requests/minute
- **Admin Users:** 1000 requests/minute
- **Unauthenticated:** 20 requests/minute

---

## Interactive Documentation

Visit the interactive API documentation at:
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

---

## SDK Examples

### Python

```python
import requests

class FakeReviewAPIClient:
    def __init__(self, base_url="http://localhost:8000/api/v1"):
        self.base_url = base_url
        self.token = None
    
    def login(self, username, password):
        response = requests.post(
            f"{self.base_url}/auth/login",
            json={"username": username, "password": password}
        )
        self.token = response.json()["access_token"]
        return self.token
    
    def create_review(self, product_id, review_text):
        response = requests.post(
            f"{self.base_url}/reviews",
            headers={"Authorization": f"Bearer {self.token}"},
            json={"product_id": product_id, "review_text": review_text}
        )
        return response.json()

# Usage
client = FakeReviewAPIClient()
client.login("johndoe", "password123")
result = client.create_review(1, "Great product!")
print(f"Prediction: {result['prediction']}, Confidence: {result['confidence']}")
```

### JavaScript (Node.js)

```javascript
const axios = require('axios');

class FakeReviewAPIClient {
  constructor(baseURL = 'http://localhost:8000/api/v1') {
    this.baseURL = baseURL;
    this.token = null;
  }

  async login(username, password) {
    const response = await axios.post(`${this.baseURL}/auth/login`, {
      username,
      password
    });
    this.token = response.data.access_token;
    return this.token;
  }

  async createReview(productId, reviewText) {
    const response = await axios.post(
      `${this.baseURL}/reviews`,
      { product_id: productId, review_text: reviewText },
      { headers: { Authorization: `Bearer ${this.token}` } }
    );
    return response.data;
  }
}

// Usage
(async () => {
  const client = new FakeReviewAPIClient();
  await client.login('johndoe', 'password123');
  const result = await client.createReview(1, 'Great product!');
  console.log(`Prediction: ${result.prediction}, Confidence: ${result.confidence}`);
})();
```

---

## Support

For API support, questions, or issues:
- Check the [troubleshooting guide](TROUBLESHOOTING.md)
- Open an issue on GitHub
- Refer to the [FAQ](FAQ.md)

