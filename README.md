# 🔍 Fake Review Detection API

ML-powered FastAPI system for detecting fake product reviews with sentiment analysis.

[![FastAPI](https://img.shields.io/badge/FastAPI-0.109-009688?logo=fastapi)](https://fastapi.tiangolo.com)
[![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)](https://python.org)
[![scikit-learn](https://img.shields.io/badge/sklearn-1.3-F7931E?logo=scikit-learn)](https://scikit-learn.org)

---

## Features

- 🤖 **ML Detection** - SVM/Naive Bayes classifiers with 85%+ accuracy
- 😊 **Sentiment Analysis** - TextBlob-powered emotion scoring
- 🔐 **JWT Auth** - Secure token-based authentication
- 📊 **Admin Dashboard** - Statistics and bulk operations
- 📚 **Auto Docs** - Interactive API documentation at `/docs`

---

## Quick Start

```bash
# Clone and setup
git clone <repo-url>
cd fake-review-detection
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Download NLTK data
python -c "import nltk; nltk.download('brown'); nltk.download('punkt')"

# Train model
python scripts/train_model.py

# Start server
python start.py
```

**Access**: http://localhost:8000/docs

---

## Installation Issues?

### Python 3.14 Users
```bash
# Use precompiled wheels
pip install --only-binary :all: -r requirements.txt

# Or use Python 3.10-3.12 (recommended)
```

### pandas Build Errors
```bash
# Update tools
python -m pip install --upgrade pip setuptools wheel

# Try specific version
pip install pandas==2.2.0
```

### NLTK Data Missing
```bash
python -c "import nltk; nltk.download('all')"
```

---

## Project Structure

```
app/
├── main.py              # FastAPI app
├── api/routes/          # Endpoints
├── ml/                  # ML model
├── services/            # Business logic
├── db/                  # Database layer
└── schemas/             # Pydantic models

scripts/train_model.py   # Model training
data/                    # Training dataset
model/                   # Trained models
```

---

## API Endpoints

### Authentication
```bash
POST /api/v1/auth/signup        # Register user
POST /api/v1/auth/login         # Get JWT token
POST /api/v1/auth/admin/login   # Admin login
```

### Reviews (Requires Auth)
```bash
POST   /api/v1/reviews                  # Create review (auto-detect fake)
GET    /api/v1/reviews/my-reviews       # User's reviews
GET    /api/v1/reviews/product/{name}   # Product reviews
DELETE /api/v1/reviews/{id}             # Delete review
```

### Products (Requires Auth)
```bash
GET    /api/v1/products        # List all
POST   /api/v1/products        # Create (Admin)
PUT    /api/v1/products/{id}   # Update (Admin)
DELETE /api/v1/products/{id}   # Delete (Admin)
```

### Admin (Requires Admin Auth)
```bash
GET    /api/v1/admin/reviews           # All reviews
GET    /api/v1/admin/reviews/stats     # Statistics
DELETE /api/v1/admin/reviews/fake      # Bulk delete fake
```

---

## Usage Example

```python
import requests

BASE = "http://localhost:8000/api/v1"

# 1. Register
requests.post(f"{BASE}/auth/signup", json={
    "username": "john",
    "password": "pass123",
    "email": "john@example.com"
})

# 2. Login
resp = requests.post(f"{BASE}/auth/login", json={
    "username": "john",
    "password": "pass123"
})
token = resp.json()["access_token"]

# 3. Create review (with fake detection)
headers = {"Authorization": f"Bearer {token}"}
resp = requests.post(f"{BASE}/reviews", headers=headers, json={
    "product_id": 1,
    "review_text": "Amazing product! Highly recommend."
})

result = resp.json()
print(f"Prediction: {result['prediction']}")      # "Genuine" or "Fake"
print(f"Confidence: {result['confidence']:.2%}")  # 87.5%
print(f"Rating: {result['rating']}/10")           # 7.5/10
```

---

## Machine Learning

### Training
```bash
python scripts/train_model.py
```

**Process:**
1. Loads `data/deceptive-opinion.csv` (1,600 labeled reviews)
2. Trains Naive Bayes, SVM, and Logistic Regression
3. Compares with cross-validation
4. Saves best model to `model/`

### Models
- **SVM (Linear)** - Usually best (89% accuracy)
- **Naive Bayes** - Fast baseline (86% accuracy)
- **Logistic Regression** - Good balance (87% accuracy)

### Pipeline
```
Review Text → CountVectorizer → ML Model → Prediction
                (5000 features)   (SVM)     (Fake/Genuine)
```

---

## Configuration

Create `.env` from `env.example`:

```bash
# Generate secret key
openssl rand -hex 32

# .env
SECRET_KEY=<generated-key>
ADMIN_USERNAME=admin
ADMIN_PASSWORD=<strong-password>
DEBUG=False  # Production
```

---

## Deployment

### Heroku
```bash
heroku create app-name
heroku config:set SECRET_KEY=<your-key>
git push heroku main
```

### Docker
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
RUN python -c "import nltk; nltk.download('brown')"
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0"]
```

```bash
docker build -t fake-review-api .
docker run -p 8000:8000 fake-review-api
```

---

## Development

```bash
# Format code
black app/

# Type checking
mypy app/

# Run tests
pytest tests/
```

---

## Database Schema

```sql
-- Customers
CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    username VARCHAR(20) UNIQUE,
    password VARCHAR(255),
    email VARCHAR(40)
);

-- Products
CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name VARCHAR(100),
    price VARCHAR(20),
    description VARCHAR(500)
);

-- Reviews
CREATE TABLE reviews (
    id INTEGER PRIMARY KEY,
    customer VARCHAR(20),
    name VARCHAR(100),        -- Product name
    type VARCHAR(20),         -- "Fake" or "Genuine"
    rating VARCHAR(10),       -- 0-10 sentiment score
    review VARCHAR(1000),
    FOREIGN KEY (customer) REFERENCES customers(username)
);
```

---

## Performance

- **Response Time**: <100ms average
- **Model Accuracy**: 85-89%
- **Throughput**: 1000+ requests/sec (with gunicorn)
- **Memory**: ~200MB (model loaded)

---

## Troubleshooting

### Model Not Found
```bash
python scripts/train_model.py
```

### Permission Errors
```bash
# Windows: Run as Administrator
# Linux/Mac:
sudo chown -R $USER:$USER .
```

### Port Already in Use
```bash
# Change port
uvicorn app.main:app --port 8001
```

---

## Architecture

```
Client → FastAPI → Services → ML + DB → SQLite
          ↓
      Pydantic     JWT Auth
      Validation   
```

**Layers:**
- **API Routes** - FastAPI endpoints
- **Services** - Business logic
- **DB** - CRUD operations
- **ML** - Model inference
- **Schemas** - Validation

---

## Contributing

```bash
git checkout -b feature/amazing-feature
git commit -m "Add amazing feature"
git push origin feature/amazing-feature
```

---

## License

MIT License - see LICENSE file

---

## Support

- **Docs**: http://localhost:8000/docs
- **Issues**: GitHub Issues
- **Email**: your-email@example.com

---

**Built with FastAPI, scikit-learn, and ❤️**
