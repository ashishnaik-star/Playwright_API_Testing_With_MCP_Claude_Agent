# 🚀 Quick Start Guide

## ⚡ 5-Minute Setup

### 1. Activate Virtual Environment
```powershell
.\venv\Scripts\Activate.ps1
```

### 2. Run All Tests
```powershell
pytest
```

### 3. View Test Report
```powershell
allure serve allure-results
```

---

## 📋 Common Commands

### Testing
```powershell
# Run all tests
pytest

# Run with detailed output
pytest -v

# Run specific test file
pytest tests/test_basic_api_methods.py

# Run specific test
pytest tests/test_basic_api_methods.py::TestGetMethods::test_get_method

# Run smoke tests only
pytest -m smoke

# Run authentication tests only
pytest -m auth

# Run with print statements visible
pytest -s

# Stop on first failure
pytest -x
```

### Reports
```powershell
# Generate Allure report
pytest --alluredir=allure-results

# Serve Allure report
allure serve allure-results
```

### Using Makefile (if installed)
```powershell
make test              # Run all tests
make test-verbose      # Run with verbose output
make test-smoke        # Run smoke tests
make test-auth         # Run auth tests
make allure            # Serve Allure report
make clean             # Clean cache and results
```

---

## 📁 Project Files Overview

| File | Purpose |
|------|---------|
| `config.py` | API URLs and test data |
| `conftest.py` | Pytest fixtures setup |
| `requirements.txt` | Python dependencies |
| `pytest.ini` | Test runner configuration |
| `README.md` | Full documentation |
| `STRUCTURE.md` | Detailed structure docs |
| `tests/` | All test modules |
| `utils/` | Helper utilities |
| `allure-results/` | Test reports (auto-generated) |

---

## 🧪 Test Structure

```
tests/
├── test_basic_api_methods.py
│   ├── TestGetMethods
│   │   ├── test_get_method
│   │   └── test_get_with_id
│   ├── TestPostMethod
│   │   └── test_post_method
│   ├── TestPutMethod
│   │   └── test_put_method
│   └── TestDeleteMethod
│       └── test_delete_with_id
│
├── test_authentication_methods.py
│   └── TestAuthenticationMethods
│       ├── test_basic_authentication
│       ├── test_token_based_authentication
│       ├── test_bearer_token_authentication
│       └── test_api_key_authentication
│
└── test_api_with_authentication.py
    └── TestAuthenticatedOperations
        └── test_patch_with_cookies
```

---

## 🔒 Authentication Methods Tested

1. **Basic Auth** - Username/Password in Base64
2. **Token Auth** - Session token in Cookie header
3. **Bearer Token** - OAuth 2.0 style authentication
4. **API Key** - Key in query parameters or headers

---

## 📊 Current Test Status

✅ **10/10 tests PASSING**

- ✅ GET method tests
- ✅ POST method tests  
- ✅ PUT method tests
- ✅ DELETE method tests
- ✅ Basic authentication
- ✅ Token-based authentication
- ✅ Bearer token authentication
- ✅ API key authentication
- ✅ PATCH with authentication
- ✅ Complex workflows

---

## 🛠️ Useful Tips

### View Python Path
```powershell
.\venv\Scripts\python -c "import sys; print(sys.executable)"
```

### Check Installed Packages
```powershell
.\venv\Scripts\pip list
```

### Upgrade pip
```powershell
.\venv\Scripts\python -m pip install --upgrade pip
```

### Install a New Package
```powershell
.\venv\Scripts\pip install package_name
```

### Freeze Current Dependencies
```powershell
.\venv\Scripts\pip freeze > requirements.txt
```

---

## 🐛 Troubleshooting

### Tests fail with "Module not found"
```powershell
# Reinstall dependencies
.\venv\Scripts\pip install -r requirements.txt
```

### Playwright browser error
```powershell
# Reinstall browsers
.\venv\Scripts\playwright install
```

### Port already in use (Allure)
```powershell
# Use different port
allure serve allure-results --port 8888
```

### Clear pytest cache
```powershell
rmdir /s /q .pytest_cache
```

---

## 📚 Documentation Files

- **README.md** - Full project documentation
- **STRUCTURE.md** - Detailed structure and organization
- **QUICKSTART.md** - This file
- **.env.example** - Environment variables template
- **.gitignore** - Git ignore rules

---

## 🎯 Next Steps

1. ✅ Run tests: `pytest`
2. ✅ View report: `allure serve allure-results`
3. ✅ Explore test files: `tests/`
4. ✅ Modify test data: Edit `config.py`
5. ✅ Add new tests: Create new test files in `tests/`

---

## 📞 Getting Help

1. Check `README.md` for full documentation
2. Check `STRUCTURE.md` for architecture details
3. Read test docstrings for test descriptions
4. Check Allure report for visual test results

---

**Happy Testing! 🎉**

