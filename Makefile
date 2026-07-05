.PHONY: help install install-backend install-frontend backend frontend dev test clean lint format docs docs-serve docs-build

# Colors for output
BLUE := \033[0;34m
GREEN := \033[0;32m
YELLOW := \033[0;33m
RED := \033[0;31m
NC := \033[0m # No Color

help: ## Show this help message
	@echo "$(BLUE)AstralMath - Development Commands$(NC)"
	@echo ""
	@echo "$(GREEN)Available targets:$(NC)"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  $(YELLOW)%-20s$(NC) %s\n", $$1, $$2}'

install: install-backend install-frontend ## Install all dependencies (backend + frontend)
	@echo "$(GREEN)✓ All dependencies installed$(NC)"

install-backend: ## Install Python backend dependencies
	@echo "$(BLUE)Installing backend dependencies...$(NC)"
	@uv sync
	@echo "$(GREEN)✓ Backend dependencies installed$(NC)"

install-frontend: ## Install Vue.js frontend dependencies
	@echo "$(BLUE)Installing frontend dependencies...$(NC)"
	@cd astralmath-ui && npm install
	@echo "$(GREEN)✓ Frontend dependencies installed$(NC)"

backend: ## Run backend API server (port 8001)
	@echo "$(BLUE)Starting backend server on http://localhost:8001$(NC)"
	@uv run uvicorn astralmath.web:app --host 0.0.0.0 --port 8001 --reload

frontend: ## Run frontend dev server (port 5173)
	@echo "$(BLUE)Starting frontend dev server on http://localhost:5173$(NC)"
	@cd astralmath-ui && npm run dev

dev: ## Run both backend and frontend in parallel
	@echo "$(GREEN)Starting AstralMath in development mode...$(NC)"
	@echo "$(BLUE)Backend:  http://localhost:8001$(NC)"
	@echo "$(BLUE)Frontend: http://localhost:5173$(NC)"
	@echo ""
	@$(MAKE) -j2 backend frontend

dev-tmux: ## Run backend and frontend in separate tmux panes
	@echo "$(GREEN)Starting AstralMath in tmux...$(NC)"
	@tmux new-session -d -s astralmath
	@tmux split-window -h -t astralmath
	@tmux send-keys -t astralmath:0.0 'make backend' C-m
	@tmux send-keys -t astralmath:0.1 'make frontend' C-m
	@tmux attach-session -t astralmath

test: ## Run Python tests
	@echo "$(BLUE)Running tests...$(NC)"
	@uv run pytest -v
	@echo "$(GREEN)✓ Tests passed$(NC)"

test-coverage: ## Run tests with coverage report
	@echo "$(BLUE)Running tests with coverage...$(NC)"
	@uv run pytest --cov=astralmath --cov-report=html --cov-report=term
	@echo "$(GREEN)✓ Coverage report generated in htmlcov/$(NC)"

lint: ## Run linting on Python code
	@echo "$(BLUE)Running linters...$(NC)"
	@uv run ruff check astralmath/
	@echo "$(GREEN)✓ Linting complete$(NC)"

format: ## Format Python code with black
	@echo "$(BLUE)Formatting code...$(NC)"
	@uv run black astralmath/
	@echo "$(GREEN)✓ Code formatted$(NC)"

clean: ## Clean up generated files and caches
	@echo "$(BLUE)Cleaning up...$(NC)"
	@find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	@find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
	@find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	@find . -type d -name ".ruff_cache" -exec rm -rf {} + 2>/dev/null || true
	@find . -type f -name "*.pyc" -delete 2>/dev/null || true
	@rm -rf htmlcov/ .coverage 2>/dev/null || true
	@cd astralmath-ui && rm -rf node_modules/.vite 2>/dev/null || true
	@echo "$(GREEN)✓ Cleanup complete$(NC)"

build-frontend: ## Build frontend for production
	@echo "$(BLUE)Building frontend for production...$(NC)"
	@cd astralmath-ui && npm run build
	@echo "$(GREEN)✓ Frontend built in astralmath-ui/dist/$(NC)"

preview-frontend: ## Preview production build of frontend
	@echo "$(BLUE)Previewing production build...$(NC)"
	@cd astralmath-ui && npm run preview

backend-prod: ## Run backend in production mode
	@echo "$(BLUE)Starting backend in production mode...$(NC)"
	@uv run uvicorn astralmath.web:app --host 0.0.0.0 --port 8001 --workers 4

health-check: ## Check if backend is running
	@echo "$(BLUE)Checking backend health...$(NC)"
	@curl -s http://localhost:8001/health | jq . || echo "$(RED)Backend not responding$(NC)"

api-docs: ## Open API documentation in browser
	@echo "$(BLUE)Opening API docs at http://localhost:8001/docs$(NC)"
	@open http://localhost:8001/docs || xdg-open http://localhost:8001/docs || echo "Please open http://localhost:8001/docs in your browser"

docs: docs-serve ## Alias for docs-serve

docs-install: ## Install documentation dependencies
	@echo "$(BLUE)Installing documentation dependencies...$(NC)"
	@uv sync --extra docs
	@echo "$(GREEN)✓ Documentation dependencies installed$(NC)"

docs-serve: ## Serve documentation locally (http://localhost:8003)
	@echo "$(BLUE)Serving documentation at http://localhost:8003$(NC)"
	@cd documentation && uv run mkdocs serve -a localhost:8003

docs-build: ## Build documentation for deployment
	@echo "$(BLUE)Building documentation...$(NC)"
	@cd documentation && uv run mkdocs build
	@echo "$(GREEN)✓ Documentation built in documentation/site/$(NC)"

# Default target
.DEFAULT_GOAL := help
