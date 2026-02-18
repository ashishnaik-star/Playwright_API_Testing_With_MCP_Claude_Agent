.PHONY: help install test test-verbose test-markers clean report allure env

help:
	@echo "API Automation Playwright Project - Available Commands"
	@echo ""
	@echo "Setup:"
	@echo "  make env              - Create virtual environment"
	@echo "  make install          - Install dependencies"
	@echo ""
	@echo "Testing:"
	@echo "  make test             - Run all tests"
	@echo "  make test-verbose     - Run tests with verbose output"
	@echo "  make test-smoke       - Run smoke tests only"
	@echo "  make test-auth        - Run authentication tests only"
	@echo "  make test-api         - Run API tests only"
	@echo ""
	@echo "Reporting:"
	@echo "  make report           - Generate Allure report"
	@echo "  make allure           - Serve Allure report in browser"
	@echo ""
	@echo "Maintenance:"
	@echo "  make clean            - Clean cache and results directories"
	@echo "  make clean-all        - Clean everything including venv"

# Setup targets
env:
	python -m venv venv
	@echo "Virtual environment created. Activate with: .\venv\Scripts\Activate.ps1"

install:
	.\venv\Scripts\pip install -r requirements.txt
	.\venv\Scripts\playwright install

# Testing targets
test:
	.\venv\Scripts\python -m pytest tests/ --alluredir=allure-results

test-verbose:
	.\venv\Scripts\python -m pytest tests/ -v --alluredir=allure-results

test-smoke:
	.\venv\Scripts\python -m pytest tests/ -m smoke -v --alluredir=allure-results

test-auth:
	.\venv\Scripts\python -m pytest tests/ -m auth -v --alluredir=allure-results

test-api:
	.\venv\Scripts\python -m pytest tests/ -m api -v --alluredir=allure-results

# Reporting targets
report:
	.\venv\Scripts\python -m pytest tests/ --alluredir=allure-results
	@echo "Allure results generated in allure-results directory"

allure:
	allure serve allure-results

# Maintenance targets
clean:
	@echo "Cleaning cache and test results..."
	rmdir /s /q __pycache__ 2>nul || true
	rmdir /s /q .pytest_cache 2>nul || true
	rmdir /s /q allure-results 2>nul || true
	del pytest.log 2>nul || true
	@echo "Clean completed"

clean-all: clean
	@echo "Removing virtual environment..."
	rmdir /s /q venv 2>nul || true
	@echo "Full clean completed"

