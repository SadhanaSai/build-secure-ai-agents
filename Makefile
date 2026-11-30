PYTHON ?= python3.12
VENV   := .venv
BIN    := $(VENV)/bin

.DEFAULT_GOAL := help
.PHONY: help install lint format typecheck test check run clean

help: ## Show available targets
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-12s\033[0m %s\n", $$1, $$2}'

$(BIN)/activate: pyproject.toml
	$(PYTHON) -m venv $(VENV)
	$(BIN)/pip install --upgrade pip
	$(BIN)/pip install -e ".[dev]"
	@touch $(BIN)/activate

install: $(BIN)/activate ## Create venv and install dependencies

lint: install ## Run ruff lint and format checks
	$(BIN)/ruff check .
	$(BIN)/ruff format --check .

format: install ## Auto-format code with ruff
	$(BIN)/ruff check --fix .
	$(BIN)/ruff format .

typecheck: install ## Run mypy in strict mode
	$(BIN)/mypy

test: install ## Run the test suite
	$(BIN)/pytest -q

check: lint typecheck test ## Run lint, typecheck, and tests (what CI runs)

run: install ## Run the API locally with auto-reload
	$(BIN)/uvicorn api.main:app --reload --host 127.0.0.1 --port 8000

clean: ## Remove venv and caches
	rm -rf $(VENV) .pytest_cache .mypy_cache .ruff_cache *.egg-info
