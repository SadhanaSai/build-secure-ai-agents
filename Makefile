PYTHON ?= python3.12
VENV   := .venv
BIN    := $(VENV)/bin

.PHONY: install test lint run up down

install: ## Create a virtualenv and install dependencies
	$(PYTHON) -m venv $(VENV)
	$(BIN)/pip install -e ".[dev]"

test: ## Run tests
	$(BIN)/pytest -q

lint: ## Check code style and security rules
	$(BIN)/ruff check .
	$(BIN)/ruff format --check .

run: ## Start the API locally at http://127.0.0.1:8000
	$(BIN)/uvicorn api.main:app --reload

up: ## Build and start everything in Docker
	docker compose up --build -d

down: ## Stop everything in Docker
	docker compose down
