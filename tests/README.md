# Test Suite

This directory contains the automated test suite for the Fake Review Detection API.

## Structure

```
tests/
├── __init__.py              # Test package marker
├── conftest.py              # Pytest configuration and fixtures
├── test_auth.py             # Authentication tests
├── test_reviews.py          # Review endpoint tests
├── test_products.py         # Product endpoint tests
├── test_admin.py            # Admin endpoint tests
└── README.md                # This file
```

## Running Tests

### Run All Tests

```bash
pytest
```

### Run Specific Test File

```bash
pytest tests/test_auth.py
pytest tests/test_reviews.py
```

### Run Specific Test Class

```bash
pytest tests/test_auth.py::TestAuthEndpoints
```

### Run Specific Test

```bash
pytest tests/test_auth.py::TestAuthEndpoints::test_login_success
```

### Run with Verbose Output

```bash
pytest -v
```

### Run with Coverage

```bash
pytest --cov=app --cov-report=html
```

Open `htmlcov/index.html` to view the coverage report.

### Run Integration Tests Only

```bash
pytest -m integration
```

### Run Without Integration Tests

```bash
pytest -m "not integration"
```

## Test Markers

- `@pytest.mark.integration` - Integration tests that test multiple components
- `@pytest.mark.slow` - Slow tests that take significant time
- `@pytest.mark.skip` - Skip specific tests
- `@pytest.mark.skipif` - Conditionally skip tests

## Fixtures

Common fixtures available in `conftest.py`:

### `client`
FastAPI test client for making requests.

```python
def test_example(client):
    response = client.get("/health")
    assert response.status_code == 200
```

### `auth_token`
JWT token for authenticated requests.

```python
def test_protected_endpoint(client, auth_token):
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = client.get("/api/v1/reviews/my-reviews", headers=headers)
    assert response.status_code == 200
```

### `admin_token`
JWT token for admin authenticated requests.

```python
def test_admin_endpoint(client, admin_token):
    headers = {"Authorization": f"Bearer {admin_token}"}
    response = client.get("/api/v1/admin/reviews", headers=headers)
    assert response.status_code == 200
```

### `sample_review_data`
Sample review data for testing.

```python
def test_create_review(client, auth_token, sample_review_data):
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = client.post("/api/v1/reviews", headers=headers, json=sample_review_data)
    assert response.status_code in [200, 201]
```

### `sample_product_data`
Sample product data for testing.

### `fake_review_data`
Sample fake-looking review data.

### `genuine_review_data`
Sample genuine-looking review data.

## Writing New Tests

### Test Structure

Follow the AAA pattern (Arrange, Act, Assert):

```python
def test_example(client, auth_token):
    # Arrange
    headers = {"Authorization": f"Bearer {auth_token}"}
    data = {"key": "value"}
    
    # Act
    response = client.post("/api/v1/endpoint", headers=headers, json=data)
    
    # Assert
    assert response.status_code == 200
    assert "key" in response.json()
```

### Test Naming

- Use descriptive names: `test_<what>_<condition>_<expected>`
- Examples:
  - `test_login_with_valid_credentials_returns_token`
  - `test_create_review_without_auth_returns_401`
  - `test_delete_nonexistent_product_returns_404`

### Test Classes

Group related tests in classes:

```python
class TestReviewEndpoints:
    """Test suite for review functionality."""
    
    def test_create_review(self, client, auth_token):
        pass
    
    def test_get_reviews(self, client, auth_token):
        pass
```

## Continuous Integration

Tests run automatically on:
- Every push to `main` or `develop`
- Every pull request
- Scheduled nightly builds

See `.github/workflows/ci.yml` for CI configuration.

## Test Coverage Goals

- **Overall Coverage:** > 80%
- **Core Business Logic:** > 90%
- **API Endpoints:** 100%
- **Error Handling:** > 85%

## Troubleshooting

### Test Database Issues

Tests use the same SQLite database as the application. Consider using a separate test database:

```python
# conftest.py
@pytest.fixture(scope="session", autouse=True)
def setup_test_database():
    # Create test database
    test_db = "test_sqlite.db"
    os.environ["DATABASE_URL"] = f"sqlite:///{test_db}"
    yield
    # Cleanup
    if os.path.exists(test_db):
        os.remove(test_db)
```

### Authentication Failures

If authentication tests fail:
1. Ensure the database has the required tables
2. Check that default credentials are correct in `.env`
3. Verify JWT secret key is set

### Model Not Found Errors

If ML prediction tests fail:
1. Train the model: `python scripts/train_model.py`
2. Ensure model files exist in `model/` directory
3. Check model path configuration

## Best Practices

1. **Isolate Tests:** Each test should be independent
2. **Use Fixtures:** Reuse setup code via fixtures
3. **Mock External Dependencies:** Don't rely on external services
4. **Test Edge Cases:** Include boundary conditions
5. **Keep Tests Fast:** Long-running tests in separate suite
6. **Clear Assertions:** Use descriptive assertion messages
7. **Cleanup:** Remove test data after tests complete

## Resources

- [Pytest Documentation](https://docs.pytest.org/)
- [FastAPI Testing](https://fastapi.tiangolo.com/tutorial/testing/)
- [TestClient Documentation](https://fastapi.tiangolo.com/reference/testclient/)

## Support

For test-related questions:
- Review this documentation
- Check existing test examples
- Open an issue with the `testing` label

