VENV := .venv
BIN  := $(VENV)/bin

.PHONY: install test lint run

install: ## Create a virtualenv and install dependencies
	python3.12 -m venv $(VENV)
	$(BIN)/pip install -e ".[dev]"

test: ## Run tests
	$(BIN)/pytest -q

lint: ## Check code style and security rules
	$(BIN)/ruff check .
	$(BIN)/ruff format --check .

run: ## Start the API at http://127.0.0.1:8000
	$(BIN)/uvicorn api.main:app --reload
