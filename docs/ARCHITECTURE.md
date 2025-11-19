# System Architecture

## Overview

The Fake Review Detection API follows a clean, layered architecture pattern with clear separation of concerns. This document describes the system's architectural design, component interactions, and design decisions.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                         Client Layer                         │
│  (Web Browsers, Mobile Apps, API Clients, curl, Postman)   │
└────────────────────────┬────────────────────────────────────┘
                         │ HTTP/HTTPS
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                      API Gateway Layer                       │
│                    FastAPI Application                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │ CORS         │  │ Authentication│  │ Rate Limiting│     │
│  │ Middleware   │  │ Middleware    │  │ (Future)     │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                      Route Layer                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │ Auth Routes  │  │Review Routes │  │Product Routes│     │
│  │ /auth/*      │  │ /reviews/*   │  │ /products/*  │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
│  ┌──────────────┐                                           │
│  │ Admin Routes │                                           │
│  │ /admin/*     │                                           │
│  └──────────────┘                                           │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                      Service Layer                           │
│          (Business Logic & Orchestration)                    │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │ AuthService  │  │ReviewService │  │ProductService│     │
│  │ - Register   │  │ - Create     │  │ - CRUD       │     │
│  │ - Login      │  │ - Get        │  │ - Search     │     │
│  │ - Validate   │  │ - Update     │  │ - Validate   │     │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘     │
│         │                  │                  │              │
└─────────┼──────────────────┼──────────────────┼──────────────┘
          │                  │                  │
          │      ┌───────────┴──────────┐      │
          │      │                       │      │
          ▼      ▼                       ▼      ▼
┌──────────────────┐          ┌──────────────────────┐
│   ML Layer       │          │   Database Layer     │
│                  │          │                      │
│ ┌──────────────┐ │          │ ┌──────────────┐    │
│ │ ML Model     │ │          │ │ CRUD         │    │
│ │ - Predict    │ │          │ │ Operations   │    │
│ │ - Load Model │ │          │ └──────┬───────┘    │
│ └──────────────┘ │          │        │             │
│ ┌──────────────┐ │          │        ▼             │
│ │ Sentiment    │ │          │ ┌──────────────┐    │
│ │ Analyzer     │ │          │ │ SQLite DB    │    │
│ │ - TextBlob   │ │          │ │ - Customers  │    │
│ └──────────────┘ │          │ │ - Products   │    │
│ ┌──────────────┐ │          │ │ - Reviews    │    │
│ │ Pipeline     │ │          │ └──────────────┘    │
│ │ - Train      │ │          │                      │
│ │ - Evaluate   │ │          └──────────────────────┘
│ └──────────────┘ │
└──────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                      Core Layer                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │ Config       │  │ Security     │  │ Schemas      │     │
│  │ - Settings   │  │ - JWT        │  │ - Validation │     │
│  │ - Env Vars   │  │ - Hashing    │  │ - Pydantic   │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
└─────────────────────────────────────────────────────────────┘
```

## Architectural Patterns

### 1. Layered Architecture

The system follows a **4-tier layered architecture**:

#### **Presentation Layer (API Routes)**
- **Responsibility:** HTTP request/response handling
- **Components:** FastAPI route handlers
- **Location:** `app/api/routes/`
- **Key Features:**
  - Request validation
  - Response formatting
  - HTTP status code management
  - Swagger/OpenAPI documentation

#### **Business Logic Layer (Services)**
- **Responsibility:** Core business logic and orchestration
- **Components:** Service classes
- **Location:** `app/services/`
- **Key Features:**
  - Business rule enforcement
  - Cross-cutting concerns
  - Service composition
  - Transaction management

#### **Data Access Layer (Database)**
- **Responsibility:** Database operations and persistence
- **Components:** CRUD operations
- **Location:** `app/db/`
- **Key Features:**
  - SQL query execution
  - Data mapping
  - Connection management
  - Transaction handling

#### **Machine Learning Layer**
- **Responsibility:** ML model inference and training
- **Components:** Model wrapper, pipeline
- **Location:** `app/ml/`
- **Key Features:**
  - Model loading and caching
  - Prediction generation
  - Model training pipeline
  - Feature engineering

### 2. Dependency Injection

FastAPI's dependency injection system is used throughout:

```python
# Dependency definition
def get_current_user(token: str = Depends(oauth2_scheme)):
    # Validate token and return user
    pass

# Usage in route
@router.get("/my-reviews")
async def get_my_reviews(current_user = Depends(get_current_user)):
    # current_user is automatically injected
    pass
```

**Benefits:**
- Loose coupling
- Easy testing (mock dependencies)
- Centralized configuration
- Clear dependency graph

### 3. Repository Pattern

The database layer implements a repository-like pattern:

```python
# CRUD operations abstracted
class DatabaseOperations:
    def create_review(self, review_data):
        # SQL execution
        pass
    
    def get_reviews_by_product(self, product_id):
        # SQL execution
        pass
```

**Benefits:**
- Database logic encapsulation
- Easy to switch databases
- Testable without database
- Clear data access API

## Component Details

### 1. FastAPI Application (`app/main.py`)

**Core Responsibilities:**
- Application initialization
- Middleware configuration
- Router registration
- Static file serving
- Template rendering

**Key Configurations:**
```python
# CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API versioning
app.include_router(router, prefix="/api/v1")
```

### 2. Authentication System

**Components:**
- JWT token generation
- Password hashing (bcrypt)
- Token validation
- Role-based access control

**Flow:**
```
1. User submits credentials
2. Credentials validated against database
3. JWT token generated with user claims
4. Token returned to client
5. Client includes token in Authorization header
6. Token validated on each request
7. User context extracted from token
```

**Security Features:**
- Password hashing with bcrypt (cost factor: 12)
- JWT with HS256 algorithm
- Token expiration (30 minutes)
- Secure password validation

### 3. Machine Learning Pipeline

**Components:**

#### **Model Training (`scripts/train_model.py`)**
```
1. Load dataset (deceptive-opinion.csv)
2. Preprocess text data
3. Split train/test sets
4. Train multiple models (SVM, NB, LR)
5. Cross-validate
6. Select best model
7. Save model and vectorizer
```

#### **Model Inference (`app/ml/model.py`)**
```
1. Load trained model on startup
2. Accept review text
3. Preprocess text
4. Vectorize features
5. Generate prediction
6. Return label and confidence
```

#### **Sentiment Analysis**
```
1. Accept review text
2. Calculate polarity using TextBlob
3. Map polarity [-1, 1] to rating [0, 10]
4. Return rating and sentiment score
```

**ML Models:**
- **SVM (Linear):** Primary model, 89% accuracy
- **Naive Bayes:** Fast baseline, 86% accuracy
- **Logistic Regression:** Good balance, 87% accuracy

**Feature Engineering:**
- CountVectorizer with 5000 features
- Unigrams and bigrams
- TF-IDF transformation (optional)
- Stop word removal

### 4. Database Schema

**Tables:**

#### **customers**
```sql
CREATE TABLE customers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(20) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    email VARCHAR(40) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### **products**
```sql
CREATE TABLE products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100) UNIQUE NOT NULL,
    price VARCHAR(20),
    description VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### **reviews**
```sql
CREATE TABLE reviews (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer VARCHAR(20) NOT NULL,
    name VARCHAR(100) NOT NULL,  -- Product name
    type VARCHAR(20) NOT NULL,   -- 'Genuine' or 'Fake'
    rating VARCHAR(10),          -- Sentiment rating 0-10
    review VARCHAR(1000) NOT NULL,
    confidence FLOAT,             -- Model confidence
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (customer) REFERENCES customers(username)
);
```

**Indexes:**
```sql
CREATE INDEX idx_reviews_customer ON reviews(customer);
CREATE INDEX idx_reviews_product ON reviews(name);
CREATE INDEX idx_reviews_type ON reviews(type);
```

### 5. Configuration Management

**Environment Variables:**
```bash
# Application
APP_NAME=Fake Review Detection API
APP_VERSION=2.0.0
DEBUG=False

# Security
SECRET_KEY=<secure-random-key>
ADMIN_USERNAME=admin
ADMIN_PASSWORD=<secure-password>

# Database
DATABASE_URL=sqlite:///./sqlLite.db

# ML
MODEL_PATH=./model/model.pkl
```

**Configuration Loading:**
```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str
    SECRET_KEY: str
    # ... other settings
    
    class Config:
        env_file = ".env"
```

## Design Decisions

### 1. Why FastAPI?

**Advantages:**
- ✅ Automatic OpenAPI documentation
- ✅ Built-in validation with Pydantic
- ✅ Async support for high performance
- ✅ Type hints for better IDE support
- ✅ Dependency injection system
- ✅ Modern Python 3.10+ features

### 2. Why SQLite?

**For Development:**
- ✅ Zero configuration
- ✅ File-based (easy backup)
- ✅ Built into Python
- ✅ Sufficient for moderate load

**Production Considerations:**
- Consider PostgreSQL for:
  - High concurrent writes
  - Advanced queries
  - Better scaling
  - Transaction isolation

### 3. Why SVM for Fake Detection?

**Model Comparison:**
- **SVM:** Best accuracy (89%), good with high-dimensional data
- **Naive Bayes:** Fast but lower accuracy (86%)
- **Logistic Regression:** Good balance (87%)

**SVM Advantages:**
- Effective in high-dimensional spaces
- Memory efficient (uses support vectors)
- Robust to overfitting
- Works well with text classification

### 4. Why JWT for Authentication?

**Advantages:**
- ✅ Stateless (no server-side sessions)
- ✅ Scalable (works with load balancers)
- ✅ Self-contained (includes user claims)
- ✅ Industry standard

**Security Considerations:**
- Token expiration (30 min)
- Secure secret key
- HTTPS only in production
- No sensitive data in payload

## Performance Considerations

### 1. Model Loading

**Strategy:** Load model once at startup, reuse for all requests

```python
# Singleton pattern
class MLModelSingleton:
    _instance = None
    
    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = load_model()
        return cls._instance
```

**Benefits:**
- Avoid loading model on each request
- Reduce memory usage
- Faster response times

### 2. Database Connections

**Strategy:** Connection pooling (built into SQLite)

**Considerations:**
- One connection per request
- Automatic cleanup
- No connection leaks

### 3. Caching (Future Enhancement)

**Potential Caching Targets:**
- Product list (rarely changes)
- User profile (session-based)
- Model predictions (for identical reviews)

**Technology:** Redis

## Scalability

### Horizontal Scaling

**Load Balancer Configuration:**
```
Client → Load Balancer → [API Server 1, API Server 2, API Server 3]
                              ↓           ↓           ↓
                            Shared Database
```

**Stateless Design:**
- No server-side sessions
- JWT tokens for authentication
- Each request independent

### Vertical Scaling

**Resource Optimization:**
- Increase CPU for ML inference
- Increase RAM for model caching
- SSD for database performance

### Database Scaling

**Migration Path:**
```
SQLite → PostgreSQL (single) → PostgreSQL (primary-replica) → Sharding
```

## Security Architecture

### Defense in Depth

**Layer 1: Network**
- HTTPS only
- Firewall rules
- DDoS protection

**Layer 2: Application**
- Input validation
- SQL injection prevention
- XSS protection
- CSRF tokens (for web forms)

**Layer 3: Authentication**
- JWT tokens
- Password hashing
- Token expiration
- Rate limiting

**Layer 4: Authorization**
- Role-based access control
- Resource ownership checks
- Admin-only endpoints

**Layer 5: Data**
- Password hashing
- Sensitive data encryption
- Regular backups

## Monitoring & Observability (Future)

### Metrics to Track

1. **Application Metrics:**
   - Request rate
   - Response time
   - Error rate
   - Active users

2. **ML Metrics:**
   - Prediction latency
   - Model accuracy (in production)
   - Feature drift
   - Prediction distribution

3. **Infrastructure Metrics:**
   - CPU usage
   - Memory usage
   - Disk I/O
   - Network throughput

### Logging Strategy

```python
import logging

logger = logging.getLogger(__name__)

# Log levels
logger.debug("Detailed information")
logger.info("General information")
logger.warning("Warning message")
logger.error("Error occurred")
logger.critical("Critical error")
```

**Log Aggregation:** Consider ELK Stack or Grafana Loki

## Deployment Architecture

### Docker Deployment

```
┌─────────────────────────────────────┐
│         Docker Container            │
│  ┌────────────────────────────────┐ │
│  │     FastAPI Application        │ │
│  │     (uvicorn worker)           │ │
│  └────────────────────────────────┘ │
│  ┌────────────────────────────────┐ │
│  │     SQLite Database            │ │
│  │     (mounted volume)           │ │
│  └────────────────────────────────┘ │
│  ┌────────────────────────────────┐ │
│  │     ML Model Files             │ │
│  │     (mounted volume)           │ │
│  └────────────────────────────────┘ │
└─────────────────────────────────────┘
```

### Kubernetes Deployment (Future)

```
┌─────────────────────────────────────────────────────┐
│                   Kubernetes Cluster                 │
│  ┌─────────────────────────────────────────────┐    │
│  │            Ingress Controller                │    │
│  │         (nginx/traefik)                      │    │
│  └────────────────┬────────────────────────────┘    │
│                   │                                  │
│  ┌────────────────▼────────────────────────────┐    │
│  │          Service (LoadBalancer)             │    │
│  └────────────────┬────────────────────────────┘    │
│                   │                                  │
│  ┌────────────────▼────────────────────────────┐    │
│  │     Deployment (3 replicas)                 │    │
│  │  ┌──────┐  ┌──────┐  ┌──────┐              │    │
│  │  │ Pod1 │  │ Pod2 │  │ Pod3 │              │    │
│  │  └──────┘  └──────┘  └──────┘              │    │
│  └─────────────────────────────────────────────┘    │
│                                                      │
│  ┌─────────────────────────────────────────────┐    │
│  │      Persistent Volume (Database)           │    │
│  └─────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────┘
```

## Future Enhancements

### 1. Microservices Architecture

**Service Decomposition:**
- Auth Service
- Review Service
- Product Service
- ML Service (separate)
- Notification Service

### 2. Event-Driven Architecture

**Event Bus:** Apache Kafka or RabbitMQ

**Events:**
- `ReviewCreated`
- `FakeReviewDetected`
- `UserRegistered`
- `ProductAdded`

### 3. CQRS Pattern

**Command Side:** Write operations
**Query Side:** Read operations with materialized views

**Benefits:**
- Optimized queries
- Separate scaling
- Event sourcing capability

## Conclusion

This architecture provides:
- ✅ Clear separation of concerns
- ✅ Testability
- ✅ Scalability
- ✅ Maintainability
- ✅ Security
- ✅ Performance

The modular design allows for easy evolution as requirements change.

