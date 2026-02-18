# API Automation Testing with Playwright

A comprehensive API automation testing framework using Playwright, pytest, and Allure reporting.

## 📋 Project Overview

This project provides a structured framework for automating API tests with the following features:

- **Playwright** - Modern browser automation and API testing
- **pytest** - Powerful Python testing framework
- **Allure** - Beautiful test reporting
- **Modular Architecture** - Clean, reusable code structure
- **Multiple Authentication Methods** - Basic, Bearer Token, API Key, Cookie-based
- **JSON Schema Validation** - Validate response structures

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Git
- Virtual Environment support

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd API_Automation_Playwright_AI
   ```

2. **Create and activate virtual environment**
   ```bash
   # Create virtual environment
   python -m venv venv
   
   # Activate (Windows)
   .\venv\Scripts\Activate.ps1
   
   # Activate (macOS/Linux)
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install Playwright browsers**
   ```bash
   playwright install
   ```

## 📁 Project Structure

```
API_Automation_Playwright_AI/
├── config.py                    # Configuration and test data
├── conftest.py                  # Pytest fixtures and setup
├── pytest.ini                   # Pytest configuration
├── requirements.txt             # Project dependencies
├── .gitignore                   # Git ignore rules
├── README.md                    # This file
│
├── tests/                       # Test modules
│   ├── __init__.py
│   ├── test_basic_api_methods.py        # GET, POST, PUT, DELETE tests
│   ├── test_authentication_methods.py   # Auth method tests
│   ├── test_api_with_authentication.py  # Advanced auth scenarios
│   └── test_data_schema.py              # Schema validation tests
│
├── utils/                       # Utility modules
│   ├── __init__.py
│   ├── api_client.py            # Base API client class
│   └── api_helpers.py           # Helper functions for API testing
│
├── schemas/                     # JSON schema files for validation
│   └── (add JSON schema files here)
│
├── test_data/                   # Test data files
│   └── (add test data files here)
│
└── allure-results/              # Allure report results (auto-generated)
```

## 🧪 Running Tests

### Run all tests
```bash
pytest
```

### Run tests with verbose output
```bash
pytest -v
```

### Run specific test file
```bash
pytest tests/test_basic_api_methods.py
```

### Run specific test
```bash
pytest tests/test_basic_api_methods.py::test_get_method
```

### Run tests with Allure report generation
```bash
pytest --alluredir=allure-results
```

### View Allure report
```bash
allure serve allure-results
```

## 🔐 Authentication Methods Supported

The framework includes examples for multiple authentication methods:

### 1. **Basic Authentication**
```python
headers = {"Authorization": "Basic <base64_encoded_credentials>"}
```

### 2. **Bearer Token**
```python
headers = {"Authorization": "Bearer <token>"}
```

### 3. **API Key**
```python
headers = {"X-API-Key": "<api_key>"}
```

### 4. **Cookie-based (Token in Cookie)**
```python
headers = {"Cookie": "token=<token_value>"}
```

## 📚 Key Modules

### `config.py`
Centralized configuration for:
- Base URLs for different APIs
- Test data (payloads, credentials)
- API endpoints

### `conftest.py`
Contains pytest fixtures:
- `playwright` - Session-scoped Playwright instance
- `api_client` - Fresh API context for each test

### `utils/api_client.py`
Base API client class that wraps Playwright's API context with:
- GET, POST, PUT, PATCH, DELETE methods
- Automatic URL building
- Clean interface for API calls

### `utils/api_helpers.py`
Helper functions for:
- Attaching JSON to Allure reports
- Validating response status codes
- Checking for required JSON keys
- Accessing nested dictionary values

## 🎨 Test Examples

### Basic GET Request
```python
def test_get_method(playwright: Playwright):
    api_context = playwright.request.new_context()
    api_response = api_context.get(config.base_url + '/users')
    assert api_response.status == 200
```

### POST with Data
```python
def test_post_method(playwright: Playwright):
    api_context = playwright.request.new_context()
    api_response = api_context.post(
        config.base_url + '/users',
        data=config.post_data
    )
    assert api_response.status == 201
```

### Bearer Token Authentication
```python
def test_bearer_token_auth(playwright: Playwright):
    api_context = playwright.request.new_context()
    headers = {"Authorization": "Bearer <your_token>"}
    response = api_context.get(config.base_url + '/protected', headers=headers)
    assert response.status == 200
```

## 📊 Allure Reporting

The framework automatically generates Allure reports with:
- Test execution history
- Test results and timings
- Attached request/response payloads
- Test categorization

### Generate and view report:
```bash
pytest --alluredir=allure-results
allure serve allure-results
```

## 🛠️ Configuration

### Customize Base URLs
Edit `config.py`:
```python
BASE_URL = "https://your-api.com/api"
HEROKU_BASE_URL = "https://your-other-api.com"
```

### Add Test Data
Edit `config.py` and add your test payloads:
```python
YOUR_POST_DATA = {
    "key1": "value1",
    "key2": "value2"
}
```

## 📦 Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| playwright | 1.40.0 | API testing & browser automation |
| pytest | 7.4.3 | Test framework |
| pytest-asyncio | 0.21.1 | Async test support |
| allure-pytest | 2.13.2 | Allure reporting |
| requests | 2.31.0 | HTTP library |
| python-dotenv | 1.0.0 | Environment variables |
| jsonschema | 4.20.0 | JSON validation |

## 🔍 Debugging Tests

### Print debug information
```python
print(f"Response Status: {response.status}")
print(f"Response Body: {response.json()}")
```

### Run with pytest verbosity
```bash
pytest -vv -s
```

### Run single test with breakpoints
```bash
pytest tests/test_basic_api_methods.py::test_get_method -s
```

## 🤝 Best Practices

1. **Use fixtures** - Leverage pytest fixtures for setup/teardown
2. **Modularize tests** - Keep tests focused and independent
3. **Use helper functions** - Avoid code duplication
4. **Document tests** - Add docstrings explaining test purpose
5. **Manage test data** - Use `config.py` for centralized data
6. **Validate thoroughly** - Check status codes, response structure, and data

## 📝 Adding New Tests

1. Create a new test file in `tests/` folder
2. Import necessary modules:
   ```python
   import allure
   from playwright.sync_api import Playwright
   import config
   ```

3. Create test function:
   ```python
   def test_your_api(playwright: Playwright):
       api_context = playwright.request.new_context()
       response = api_context.get(config.base_url + '/endpoint')
       assert response.status == 200
   ```

4. Run the test:
   ```bash
   pytest tests/test_your_file.py::test_your_api
   ```

## 🐛 Troubleshooting

### ImportError with playwright
```bash
pip install playwright
playwright install
```

### Pytest not found
```bash
pip install pytest
```

### Allure not found
```bash
pip install allure-pytest
```

### Port already in use (Allure)
```bash
allure serve allure-results --port 8888
```

## 🚀 CI/CD Integration

### Example GitHub Actions workflow:
```yaml
name: API Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: '3.11'
      - run: pip install -r requirements.txt
      - run: playwright install
      - run: pytest --alluredir=allure-results
```

## 📖 Resources

- [Playwright Documentation](https://playwright.dev/python/)
- [pytest Documentation](https://docs.pytest.org/)
- [Allure Documentation](https://docs.qameta.io/allure/)
- [Requests Library](https://docs.python-requests.org/)

## 📄 License

This project is open source and available under the MIT License.

## ✍️ Author

Ashish

## 🤔 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

**Last Updated**: February 2026

