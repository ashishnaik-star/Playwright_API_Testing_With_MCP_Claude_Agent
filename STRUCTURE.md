# 📊 Project Structure Documentation

## Directory Layout

```
API_Automation_Playwright_AI/
│
├── 📄 config.py                          # Configuration and test data
├── 📄 conftest.py                        # Pytest fixtures and setup
├── 📄 main.py                            # Sample Python script
├── 📄 pytest.ini                         # Pytest configuration
├── 📄 requirements.txt                   # Project dependencies
├── 📄 README.md                          # Main documentation
├── 📄 Makefile                           # Command shortcuts
├── 📄 .env.example                       # Environment variables template
├── 📄 .gitignore                         # Git ignore rules
│
├── 📁 venv/                              # Virtual environment
│   ├── Scripts/                          # Executables (python, pytest, etc.)
│   ├── Lib/                              # Python packages
│   └── Include/                          # C header files
│
├── 📁 tests/                             # Test suite
│   ├── __init__.py
│   ├── test_basic_api_methods.py         # GET, POST, PUT, DELETE tests
│   ├── test_authentication_methods.py    # Auth method tests
│   ├── test_api_with_authentication.py   # Advanced auth scenarios
│   ├── test_data_schema.py               # Schema validation tests
│   └── __pycache__/
│
├── 📁 utils/                             # Utility modules
│   ├── __init__.py
│   ├── api_client.py                     # Base API client class
│   └── api_helpers.py                    # Helper functions
│
├── 📁 schemas/                           # JSON schema files (for validation)
│
├── 📁 test_data/                         # Test data files
│
├── 📁 allure-results/                    # Allure report results (auto-generated)
│
├── 📁 .github/
│   └── workflows/
│       └── tests.yml                     # GitHub Actions CI/CD workflow
│
└── 📁 .idea/                             # PyCharm IDE settings
```

## Module Descriptions

### Core Configuration Files

#### `config.py`
- **Purpose**: Centralized configuration for all tests
- **Contains**:
  - Base URLs for different APIs
  - Test data and payloads
  - Authentication credentials (for testing)
  - API endpoints

#### `conftest.py`
- **Purpose**: Pytest configuration and shared fixtures
- **Provides**:
  - `playwright` fixture - Playwright session
  - `api_client` fixture - Fresh API context per test

#### `pytest.ini`
- **Purpose**: Pytest test runner configuration
- **Configures**:
  - Test discovery patterns
  - Allure integration
  - Test markers (smoke, auth, api, etc.)
  - Logging settings

### Test Modules

#### `test_basic_api_methods.py`
Classes:
- `TestGetMethods` - GET request tests
- `TestPostMethod` - POST request tests
- `TestPutMethod` - PUT request tests
- `TestDeleteMethod` - DELETE request tests

Key Tests:
- ✓ Fetch list of users
- ✓ Fetch user by ID
- ✓ Create new user
- ✓ Update user data
- ✓ Delete user

#### `test_authentication_methods.py`
Classes:
- `TestAuthenticationMethods` - Various auth mechanisms

Key Tests:
- ✓ Basic Authentication (Base64 encoded credentials)
- ✓ Token-Based Authentication (Cookie-based)
- ✓ Bearer Token Authentication (OAuth 2.0)
- ✓ API Key Authentication (Query parameter)

#### `test_api_with_authentication.py`
Classes:
- `TestAuthenticatedOperations` - Complex workflows

Key Tests:
- ✓ PATCH with Cookie Authentication
  - Generate token
  - Create booking
  - Update with authentication

#### `test_data_schema.py`
- Schema validation tests
- JSON structure validation

### Utility Modules

#### `utils/api_client.py`
Base API client class providing:
- `get()` - GET requests
- `post()` - POST requests
- `put()` - PUT requests
- `patch()` - PATCH requests
- `delete()` - DELETE requests
- Automatic URL building with base_url

#### `utils/api_helpers.py`
Helper functions:
- `attach_json_to_allure()` - Attach JSON to reports
- `validate_response_status()` - Verify HTTP status
- `validate_response_json_keys()` - Check required keys
- `get_nested_value()` - Access nested dict values

## Test Organization with Markers

### Available Markers
```
@pytest.mark.smoke          # Critical tests
@pytest.mark.auth           # Authentication tests
@pytest.mark.api            # API tests
@pytest.mark.get            # GET method tests
@pytest.mark.post           # POST method tests
@pytest.mark.put            # PUT method tests
@pytest.mark.patch          # PATCH method tests
@pytest.mark.delete         # DELETE method tests
@pytest.mark.slow           # Long-running tests
```

### Run Tests by Marker
```bash
# Run only smoke tests
pytest -m smoke

# Run only authentication tests
pytest -m auth

# Run only API tests
pytest -m api

# Run all except slow tests
pytest -m "not slow"
```

## Virtual Environment Structure

```
venv/
├── Scripts/
│   ├── python.exe              # Python interpreter
│   ├── pip.exe                 # Package manager
│   ├── pytest                  # Test runner
│   ├── playwright              # Playwright CLI
│   ├── allure                  # Allure CLI
│   └── activate.ps1            # Activation script (Windows)
│
├── Lib/
│   └── site-packages/
│       ├── playwright/         # Playwright package
│       ├── pytest/             # Pytest package
│       ├── allure/             # Allure package
│       └── ...other packages...
│
└── Include/
    └── python3.11/
```

## Dependencies Map

```
playwright (1.40.0)
├── greenlet (3.0.1)        - Concurrency support
├── pyee (11.0.1)           - Event emitter
└── (browsers installed separately)

pytest (7.4.3)
├── pluggy (1.6.0)          - Plugin system
├── iniconfig (2.3.0)       - Config parsing
└── packaging (26.0)        - Version handling

allure-pytest (2.13.2)
└── allure-python-commons (2.13.2)

requests (2.31.0)
├── charset-normalizer
├── idna
├── urllib3
└── certifi

jsonschema (4.20.0)
├── attrs
├── jsonschema-specifications
└── referencing
```

## Quick Command Reference

```bash
# Setup
python -m venv venv              # Create virtual environment
.\venv\Scripts\Activate.ps1      # Activate (Windows)
pip install -r requirements.txt  # Install dependencies
playwright install               # Install browsers

# Run Tests
pytest                           # All tests
pytest tests/test_basic_api_methods.py  # Specific file
pytest -k test_get_method        # Specific test
pytest -m smoke                  # By marker
pytest -v                        # Verbose output
pytest -s                        # Show prints
pytest -x                        # Stop on first failure

# Reports
pytest --alluredir=allure-results  # Generate Allure results
allure serve allure-results        # View Allure report

# Cleanup
rm -r __pycache__                # Remove cache
rm -r .pytest_cache              # Remove pytest cache
rm -r allure-results             # Remove results
```

## File Size Reference

| File | Size | Purpose |
|------|------|---------|
| config.py | ~2 KB | Configuration |
| conftest.py | ~1 KB | Pytest fixtures |
| utils/api_client.py | ~3 KB | API client |
| utils/api_helpers.py | ~2 KB | Helper functions |
| tests/test_basic_api_methods.py | ~8 KB | CRUD tests |
| tests/test_authentication_methods.py | ~6 KB | Auth tests |
| tests/test_api_with_authentication.py | ~4 KB | Advanced tests |
| requirements.txt | <1 KB | Dependencies |
| README.md | ~15 KB | Documentation |

## CI/CD Integration

### GitHub Actions Workflow (.github/workflows/tests.yml)
- Runs on: `push` and `pull_request` to main/develop
- Python versions: 3.9, 3.10, 3.11
- Steps:
  1. Checkout code
  2. Setup Python
  3. Install dependencies
  4. Install Playwright browsers
  5. Run tests with Allure reporting
  6. Upload artifacts
  7. Publish test results

## Best Practices Used

✅ **Organization**: Tests grouped in classes by functionality
✅ **Documentation**: Comprehensive docstrings on all modules
✅ **Markers**: Tests tagged for selective execution
✅ **Fixtures**: Reusable setup/teardown logic
✅ **Helpers**: Utility functions to avoid duplication
✅ **Configuration**: Centralized config management
✅ **Reporting**: Allure integration for visual reports
✅ **CI/CD**: GitHub Actions for automated testing
✅ **Virtual Env**: Isolated Python environment
✅ **Type Hints**: Improved code readability (where applicable)

## Next Steps for Enhancement

- [ ] Add API request/response logging
- [ ] Implement data-driven testing with parametrize
- [ ] Add performance monitoring
- [ ] Create test data factory pattern
- [ ] Add API response schema validation
- [ ] Implement retry logic for flaky tests
- [ ] Add environment-specific configurations
- [ ] Create API documentation generator
- [ ] Add load testing capabilities
- [ ] Implement test result notifications

