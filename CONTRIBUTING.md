# Contributing to Fake Review Detection API

First off, thank you for considering contributing to this project! 🎉

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How Can I Contribute?](#how-can-i-contribute)
- [Development Setup](#development-setup)
- [Pull Request Process](#pull-request-process)
- [Coding Standards](#coding-standards)
- [Commit Message Guidelines](#commit-message-guidelines)

## Code of Conduct

This project adheres to a Code of Conduct that all contributors are expected to follow. Please read [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) before contributing.

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check existing issues to avoid duplicates. When creating a bug report, include:

- **Clear title and description**
- **Steps to reproduce** the issue
- **Expected vs actual behavior**
- **Environment details** (OS, Python version, etc.)
- **Screenshots** if applicable
- **Error logs** or stack traces

### Suggesting Enhancements

Enhancement suggestions are welcome! Please provide:

- **Clear use case** for the enhancement
- **Expected behavior** and benefits
- **Alternative solutions** you've considered
- **Examples** of similar features in other projects

### Pull Requests

1. **Fork the repository** and create your branch from `main`
2. **Make your changes** following our coding standards
3. **Add tests** for new functionality
4. **Update documentation** if needed
5. **Ensure all tests pass**
6. **Submit your pull request**

## Development Setup

### Prerequisites

- Python 3.10+ (3.10-3.12 recommended)
- Git
- Virtual environment tool (venv, conda, etc.)

### Setup Steps

```bash
# 1. Clone your fork
git clone https://github.com/YOUR_USERNAME/Sentimental-Analysis-Fake-Review-Detection.git
cd Sentimental-Analysis-Fake-Review-Detection

# 2. Add upstream remote
git remote add upstream https://github.com/ORIGINAL_OWNER/Sentimental-Analysis-Fake-Review-Detection.git

# 3. Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 4. Install dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt

# 5. Download NLTK data
python -c "import nltk; nltk.download('brown'); nltk.download('punkt')"

# 6. Train the model
python scripts/train_model.py

# 7. Run the application
python start.py
```

### Running Tests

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

### Code Quality

```bash
# Format code with Black
black app/ tests/

# Check linting with Flake8
flake8 app/ tests/

# Type checking with MyPy
mypy app/

# Run all checks
black app/ tests/ && flake8 app/ tests/ && mypy app/ && pytest
```

## Pull Request Process

### 1. Branch Naming

Use descriptive branch names:

- `feature/add-review-filtering` - New features
- `fix/sentiment-calculation-bug` - Bug fixes
- `docs/update-api-examples` - Documentation
- `refactor/optimize-model-loading` - Code refactoring
- `test/add-auth-tests` - Adding tests

### 2. Making Changes

- **Keep changes focused** - One feature/fix per PR
- **Write clear code** - Follow PEP 8 and project standards
- **Add tests** - Maintain or improve test coverage
- **Update docs** - Keep documentation in sync with code

### 3. Commit Messages

Follow the [Conventional Commits](https://www.conventionalcommits.org/) specification:

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

**Examples:**

```
feat(api): add review filtering by date range

- Add query parameters for start_date and end_date
- Update ReviewService to handle date filtering
- Add tests for date filtering functionality

Closes #123
```

```
fix(ml): correct sentiment score calculation

The sentiment polarity was being scaled incorrectly.
Changed the formula to properly map [-1, 1] to [0, 10].

Fixes #456
```

### 4. Submit Pull Request

1. **Push your changes** to your fork
2. **Open a pull request** against the `main` branch
3. **Fill out the PR template** completely
4. **Link related issues** using keywords (Closes #123, Fixes #456)
5. **Wait for review** and address feedback
6. **Squash commits** if requested before merging

### 5. After Merge

- Delete your feature branch
- Pull the latest changes from upstream
- Update your fork

```bash
git checkout main
git pull upstream main
git push origin main
```

## Coding Standards

### Python Style Guide

- Follow [PEP 8](https://pep8.org/)
- Use **Black** for code formatting (line length: 88)
- Use **type hints** for function signatures
- Write **docstrings** for classes and functions (Google style)

### Example Code Style

```python
"""Module for handling review operations."""

from typing import List, Optional
from datetime import datetime


class ReviewService:
    """Service for managing product reviews.
    
    This service handles CRUD operations for reviews and integrates
    with the ML model for fake review detection.
    
    Attributes:
        db: Database session
        ml_model: ML model instance for predictions
    """
    
    def __init__(self, db, ml_model):
        """Initialize the review service.
        
        Args:
            db: Database session instance
            ml_model: Trained ML model for fake detection
        """
        self.db = db
        self.ml_model = ml_model
    
    def get_reviews(
        self,
        product_id: int,
        limit: int = 100,
        offset: int = 0
    ) -> List[dict]:
        """Retrieve reviews for a specific product.
        
        Args:
            product_id: ID of the product
            limit: Maximum number of reviews to return
            offset: Number of reviews to skip
            
        Returns:
            List of review dictionaries
            
        Raises:
            ValueError: If product_id is invalid
        """
        if product_id <= 0:
            raise ValueError("Product ID must be positive")
        
        # Implementation here
        pass
```

### Testing Standards

- Write tests for all new features
- Aim for >80% code coverage
- Use descriptive test names
- Follow AAA pattern (Arrange, Act, Assert)

```python
def test_review_creation_with_valid_data():
    """Test that a review is created successfully with valid data."""
    # Arrange
    review_data = {
        "product_id": 1,
        "review_text": "Great product!",
        "rating": 5
    }
    
    # Act
    result = create_review(review_data)
    
    # Assert
    assert result.id is not None
    assert result.review_text == "Great product!"
    assert result.rating == 5
```

## Project Structure

When adding new files, follow this structure:

```
app/
├── api/
│   ├── dependencies.py      # Dependency injection
│   └── routes/              # API endpoints
│       ├── auth.py
│       ├── products.py
│       └── reviews.py
├── core/
│   ├── config.py            # Configuration
│   └── security.py          # Security utilities
├── db/
│   ├── crud.py              # Database operations
│   └── database.py          # Database connection
├── ml/
│   ├── model.py             # ML model wrapper
│   └── pipeline.py          # Training pipeline
├── schemas/
│   ├── auth.py              # Pydantic schemas
│   ├── product.py
│   └── review.py
└── services/
    ├── auth_service.py      # Business logic
    ├── product_service.py
    └── review_service.py
```

## Documentation

- Update README.md for user-facing changes
- Add docstrings to all public functions/classes
- Update API documentation if endpoints change
- Include code examples for new features

## Questions?

Feel free to:
- Open an issue with the `question` label
- Join our discussions
- Reach out to maintainers

## Recognition

Contributors will be acknowledged in:
- README.md Contributors section
- Release notes
- GitHub's contributors page

Thank you for contributing! 🙌

