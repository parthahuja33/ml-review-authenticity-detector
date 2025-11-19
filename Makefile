# Makefile for Fake Review Detection API
# Provides convenient commands for common development tasks

.PHONY: help install install-dev setup train run test clean lint format docker-build docker-run docs

# Default target
.DEFAULT_GOAL := help

# Colors for output
BLUE := \033[0;34m
GREEN := \033[0;32m
YELLOW := \033[1;33m
NC := \033[0m # No Color

help: ## Show this help message
	@echo "$(BLUE)Fake Review Detection API - Available Commands$(NC)"
	@echo ""
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  $(GREEN)%-20s$(NC) %s\n", $$1, $$2}'
	@echo ""

install: ## Install production dependencies
	@echo "$(BLUE)Installing production dependencies...$(NC)"
	pip install -r requirements.txt
	@echo "$(GREEN)✓ Dependencies installed$(NC)"

install-dev: install ## Install development dependencies
	@echo "$(BLUE)Installing development dependencies...$(NC)"
	pip install -r requirements-dev.txt
	@echo "$(GREEN)✓ Development dependencies installed$(NC)"

setup: install-dev ## Complete setup (install + NLTK data + model training)
	@echo "$(BLUE)Downloading NLTK data...$(NC)"
	python -c "import nltk; nltk.download('brown'); nltk.download('punkt')"
	@echo "$(BLUE)Training ML model...$(NC)"
	python scripts/train_model.py
	@echo "$(BLUE)Setting up pre-commit hooks...$(NC)"
	pre-commit install
	@echo "$(GREEN)✓ Setup complete!$(NC)"

train: ## Train the ML model
	@echo "$(BLUE)Training ML model...$(NC)"
	python scripts/train_model.py
	@echo "$(GREEN)✓ Model trained$(NC)"

run: ## Run the development server
	@echo "$(BLUE)Starting development server...$(NC)"
	python start.py

run-prod: ## Run the production server with Gunicorn
	@echo "$(BLUE)Starting production server...$(NC)"
	gunicorn app.main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000

test: ## Run tests
	@echo "$(BLUE)Running tests...$(NC)"
	pytest -v
	@echo "$(GREEN)✓ Tests completed$(NC)"

test-cov: ## Run tests with coverage
	@echo "$(BLUE)Running tests with coverage...$(NC)"
	pytest --cov=app --cov-report=html --cov-report=term
	@echo "$(GREEN)✓ Coverage report generated in htmlcov/$(NC)"

lint: ## Run linting checks
	@echo "$(BLUE)Running linting checks...$(NC)"
	@echo "$(YELLOW)Flake8...$(NC)"
	flake8 app/ tests/
	@echo "$(YELLOW)MyPy...$(NC)"
	mypy app/ --ignore-missing-imports || true
	@echo "$(GREEN)✓ Linting complete$(NC)"

format: ## Format code with Black and isort
	@echo "$(BLUE)Formatting code...$(NC)"
	black app/ tests/ scripts/
	isort app/ tests/ scripts/
	@echo "$(GREEN)✓ Code formatted$(NC)"

format-check: ## Check code formatting without making changes
	@echo "$(BLUE)Checking code formatting...$(NC)"
	black --check app/ tests/ scripts/
	isort --check-only app/ tests/ scripts/
	@echo "$(GREEN)✓ Format check complete$(NC)"

security: ## Run security checks
	@echo "$(BLUE)Running security checks...$(NC)"
	@echo "$(YELLOW)Bandit...$(NC)"
	bandit -r app/ -ll
	@echo "$(YELLOW)Safety...$(NC)"
	safety check || true
	@echo "$(GREEN)✓ Security checks complete$(NC)"

clean: ## Clean up generated files
	@echo "$(BLUE)Cleaning up...$(NC)"
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true
	find . -type f -name "*.pyo" -delete 2>/dev/null || true
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
	rm -rf .pytest_cache .mypy_cache .coverage htmlcov/ dist/ build/
	@echo "$(GREEN)✓ Cleanup complete$(NC)"

docker-build: ## Build Docker image
	@echo "$(BLUE)Building Docker image...$(NC)"
	docker build -t fake-review-api:latest .
	@echo "$(GREEN)✓ Docker image built$(NC)"

docker-run: ## Run Docker container
	@echo "$(BLUE)Running Docker container...$(NC)"
	docker run -p 8000:8000 fake-review-api:latest

docker-compose-up: ## Start services with Docker Compose
	@echo "$(BLUE)Starting services with Docker Compose...$(NC)"
	docker-compose up -d
	@echo "$(GREEN)✓ Services started$(NC)"

docker-compose-down: ## Stop services
	@echo "$(BLUE)Stopping services...$(NC)"
	docker-compose down
	@echo "$(GREEN)✓ Services stopped$(NC)"

docs: ## Generate documentation
	@echo "$(BLUE)Documentation available in docs/$(NC)"
	@echo "  - API.md: API documentation"
	@echo "  - ARCHITECTURE.md: Architecture guide"
	@echo "  - ML_MODEL.md: ML model documentation"
	@echo "  - DEPLOYMENT.md: Deployment guide"

pre-commit: ## Run pre-commit hooks on all files
	@echo "$(BLUE)Running pre-commit hooks...$(NC)"
	pre-commit run --all-files
	@echo "$(GREEN)✓ Pre-commit checks complete$(NC)"

db-backup: ## Backup SQLite database
	@echo "$(BLUE)Backing up database...$(NC)"
	cp sqlLite.db sqlLite.db.backup_$$(date +%Y%m%d_%H%M%S)
	@echo "$(GREEN)✓ Database backed up$(NC)"

update-deps: ## Update dependencies
	@echo "$(BLUE)Updating dependencies...$(NC)"
	pip install --upgrade pip
	pip list --outdated
	@echo "$(YELLOW)Review outdated packages and update requirements.txt$(NC)"

check-all: format-check lint test security ## Run all checks (format, lint, test, security)
	@echo "$(GREEN)✓ All checks passed!$(NC)"

dev: ## Start development environment (install-dev + train + run)
	@$(MAKE) install-dev
	@$(MAKE) train
	@$(MAKE) run

ci: install test lint ## Run CI pipeline locally
	@echo "$(GREEN)✓ CI pipeline completed$(NC)"

