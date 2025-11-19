# 🔍 Fake Review Detection API

> ML-powered FastAPI system for detecting fake product reviews with sentiment analysis

<div align="center">

[![FastAPI](https://img.shields.io/badge/FastAPI-0.109-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Python](https://img.shields.io/badge/Python-3.10%20|%203.11%20|%203.12-blue?logo=python&logoColor=white)](https://python.org)
[![scikit-learn](https://img.shields.io/badge/sklearn-1.3+-F7931E?logo=scikit-learn&logoColor=white)](https://scikit-learn.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Test Coverage](https://img.shields.io/badge/coverage-80%25-green.svg)](tests/)
[![Documentation](https://img.shields.io/badge/docs-available-brightgreen.svg)](docs/)

</div>

---

## ✨ Features

<table>
<tr>
<td>

### 🤖 **ML Detection**
- SVM/Naive Bayes classifiers
- 85-89% accuracy
- Real-time predictions
- Confidence scoring

</td>
<td>

### 😊 **Sentiment Analysis**
- TextBlob-powered
- 0-10 rating scale
- Emotion scoring
- Polarity detection

</td>
</tr>
<tr>
<td>

### 🔐 **JWT Authentication**
- Secure token-based auth
- Role-based access control
- Password hashing (bcrypt)
- 30-min token expiration

</td>
<td>

### 📊 **Admin Dashboard**
- Comprehensive statistics
- Bulk operations
- Review filtering
- Performance metrics

</td>
</tr>
<tr>
<td>

### 📚 **Auto Documentation**
- Interactive Swagger UI
- ReDoc alternative
- Type-safe schemas
- Example requests

</td>
<td>

### 🚀 **Production Ready**
- Docker support
- CI/CD pipelines
- Comprehensive tests
- Monitoring ready

</td>
</tr>
</table>

---

## 🚀 Quick Start

```bash
# Clone and setup
git clone https://github.com/yourusername/Sentimental-Analysis-Fake-Review-Detection.git
cd Sentimental-Analysis-Fake-Review-Detection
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

### 🐳 Docker Quick Start

```bash
# Using Docker Compose
docker-compose up -d

# Or using Docker directly
docker build -t fake-review-api .
docker run -p 8000:8000 fake-review-api
```

---

## 📖 Table of Contents

- [Installation Issues](#installation-issues)
- [Project Structure](#project-structure)
- [API Endpoints](#api-endpoints)
- [Usage Example](#usage-example)
- [Machine Learning](#machine-learning)
- [Configuration](#configuration)
- [Deployment](#deployment)
- [Development](#development)
- [Database Schema](#database-schema)
- [Performance](#performance)
- [Documentation](#-documentation)
- [Contributing](#-contributing)
- [License](#-license)

---

## 💻 Installation Issues?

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

## 📁 Project Structure

```
Sentimental-Analysis-Fake-Review-Detection/
├── app/                          # Application code
│   ├── api/                      # API routes
│   │   ├── routes/               # Endpoint definitions
│   │   │   ├── auth.py           # Authentication endpoints
│   │   │   ├── reviews.py        # Review endpoints
│   │   │   ├── products.py       # Product endpoints
│   │   │   └── admin.py          # Admin endpoints
│   │   └── dependencies.py       # Dependency injection
│   ├── core/                     # Core functionality
│   │   ├── config.py             # Configuration management
│   │   └── security.py           # Security utilities
│   ├── db/                       # Database layer
│   │   ├── database.py           # Database connection
│   │   └── crud.py               # CRUD operations
│   ├── ml/                       # Machine learning
│   │   ├── model.py              # ML model wrapper
│   │   └── pipeline.py           # Training pipeline
│   ├── schemas/                  # Pydantic models
│   │   ├── auth.py               # Auth schemas
│   │   ├── review.py             # Review schemas
│   │   └── product.py            # Product schemas
│   ├── services/                 # Business logic
│   │   ├── auth_service.py       # Auth service
│   │   ├── review_service.py     # Review service
│   │   └── product_service.py    # Product service
│   └── main.py                   # FastAPI app
├── data/                         # Training data
│   └── deceptive-opinion.csv     # Review dataset
├── docs/                         # Documentation
│   ├── API.md                    # API documentation
│   ├── ARCHITECTURE.md           # Architecture guide
│   ├── ML_MODEL.md               # ML documentation
│   └── DEPLOYMENT.md             # Deployment guide
├── model/                        # Trained models
│   ├── model.pkl                 # Trained classifier
│   └── vectorizer.pkl            # Feature vectorizer
├── scripts/                      # Utility scripts
│   └── train_model.py            # Model training script
├── tests/                        # Test suite
│   ├── test_auth.py              # Auth tests
│   ├── test_reviews.py           # Review tests
│   ├── test_products.py          # Product tests
│   └── test_admin.py             # Admin tests
├── .github/                      # GitHub configuration
│   ├── workflows/                # CI/CD workflows
│   │   ├── ci.yml                # Main CI pipeline
│   │   └── codeql.yml            # Security scanning
│   └── ISSUE_TEMPLATE/           # Issue templates
├── static/                       # Static files
├── templates/                    # HTML templates
├── Dockerfile                    # Docker configuration
├── docker-compose.yml            # Docker Compose config
├── requirements.txt              # Production dependencies
├── requirements-dev.txt          # Development dependencies
├── .env.example                  # Environment template
├── .gitignore                    # Git ignore rules
├── .pre-commit-config.yaml       # Pre-commit hooks
├── pytest.ini                    # Pytest configuration
├── CONTRIBUTING.md               # Contribution guidelines
├── CODE_OF_CONDUCT.md            # Code of conduct
├── CHANGELOG.md                  # Version history
├── LICENSE                       # MIT License
└── README.md                     # This file
```

---

## 🔌 API Endpoints

### Authentication
```bash
POST   /api/v1/auth/signup         # Register user
POST   /api/v1/auth/login          # Get JWT token
POST   /api/v1/auth/admin/login    # Admin login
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

## 💡 Usage Example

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

## 🤖 Machine Learning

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
- **SVM (Linear)** - Usually best (89% accuracy) ⭐
- **Naive Bayes** - Fast baseline (86% accuracy)
- **Logistic Regression** - Good balance (87% accuracy)

### Pipeline
```
Review Text → CountVectorizer → ML Model → Prediction
              (5000 features)     (SVM)     (Fake/Genuine)
```

**See [ML Model Documentation](docs/ML_MODEL.md) for details**

---

## ⚙️ Configuration

Create `.env` from `.env.example`:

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

## 🚢 Deployment

### Heroku
```bash
heroku create app-name
heroku config:set SECRET_KEY=<your-key>
git push heroku main
```

### AWS / DigitalOcean / VPS
See [Deployment Guide](docs/DEPLOYMENT.md) for detailed instructions

---

## 🛠️ Development

### Setup Development Environment

```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Setup pre-commit hooks
pre-commit install
```

### Code Quality

```bash
# Format code
black app/ tests/

# Linting
flake8 app/ tests/

# Type checking
mypy app/

# Run all checks
black app/ tests/ && flake8 app/ tests/ && mypy app/
```

### Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html

# Run specific test file
pytest tests/test_reviews.py

# Run with verbose output
pytest -v
```

---

## 🗄️ Database Schema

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

## ⚡ Performance

- **Response Time**: <100ms average
- **Model Accuracy**: 85-89%
- **Throughput**: 1000+ requests/sec (with gunicorn)
- **Memory**: ~200MB (model loaded)

---

## 🏗️ Architecture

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

**See [Architecture Guide](docs/ARCHITECTURE.md) for details**

---

## 📚 Documentation

Comprehensive documentation is available in the `docs/` directory:

| Document | Description |
|----------|-------------|
| [API Documentation](docs/API.md) | Complete API reference with examples |
| [Architecture Guide](docs/ARCHITECTURE.md) | System design and architecture details |
| [ML Model Documentation](docs/ML_MODEL.md) | Machine learning pipeline and models |
| [Deployment Guide](docs/DEPLOYMENT.md) | Production deployment instructions |
| [Contributing Guide](CONTRIBUTING.md) | How to contribute to the project |

---

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

**Quick contribution steps:**

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

Please read our [Code of Conduct](CODE_OF_CONDUCT.md) before contributing.

---

## 📋 Project Status

- ✅ Core API functionality
- ✅ ML model training and inference
- ✅ Authentication and authorization
- ✅ Admin dashboard
- ✅ Comprehensive documentation
- ✅ Docker support
- ✅ CI/CD pipelines
- ✅ Test suite
- 🔄 Advanced ML models (in progress)
- 🔄 Redis caching (planned)
- 🔄 WebSocket support (planned)

---

## 🐛 Troubleshooting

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

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **Deceptive Opinion Spam Corpus** - Dataset for training
- **FastAPI** - Modern web framework
- **scikit-learn** - Machine learning library
- **TextBlob** - Natural language processing
- All our [contributors](https://github.com/yourusername/Sentimental-Analysis-Fake-Review-Detection/graphs/contributors)

---

## 📞 Support & Contact

- 📖 **Documentation**: [docs/](docs/)
- 🐛 **Issues**: [GitHub Issues](https://github.com/yourusername/Sentimental-Analysis-Fake-Review-Detection/issues)
- 💬 **Discussions**: [GitHub Discussions](https://github.com/yourusername/Sentimental-Analysis-Fake-Review-Detection/discussions)
- 📧 **Email**: your-email@example.com

---

## ⭐ Star History

If you find this project useful, please consider giving it a star! ⭐

---

<div align="center">

**Built with FastAPI, scikit-learn, and ❤️**

Made with ❤️ by [Your Name](https://github.com/yourusername)

[Report Bug](https://github.com/yourusername/Sentimental-Analysis-Fake-Review-Detection/issues) • [Request Feature](https://github.com/yourusername/Sentimental-Analysis-Fake-Review-Detection/issues) • [Documentation](docs/)

</div>
