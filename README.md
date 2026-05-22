# 🔌 REST API Automation Framework — Python + Playwright + pytest

A production-grade REST API test automation framework built with **Python**, **Playwright**, and **pytest**. Targets the [Restful Booker](https://restful-booker.herokuapp.com) and [Restful API Dev](https://api.restful-api.dev) public APIs. Designed with clean architecture, full HTTP method coverage, and comprehensive validation.

---

## 🚀 Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.11+ | Core language |
| Playwright (Python) | HTTP request context engine |
| pytest | Test runner and fixture management |
| jsonschema | JSON Schema validation |
| pytest-html | HTML test reporting |
| allure-pytest | Advanced interactive reporting |
| pytest-xdist | Parallel test execution |
| python-dotenv | Environment variable management |

---

## 🏗️ Framework Architecture

```
api_framework/
│
├── config/
│   └── config.py              # Centralised config — URLs, endpoints, paths
│
├── utils/
│   ├── api_client.py          # Reusable API client — wraps all HTTP methods
│   ├── assertions.py          # Custom assertion helpers with clear messages
│   ├── auth_helper.py         # Auth utilities — Basic, Bearer, Cookie Token
│   └── file_utils.py          # JSON file read/write utilities
│
├── tests/
│   ├── test_authentication.py       # Basic Auth, Bearer Token, Cookie Token
│   ├── test_booking_crud.py         # Full CRUD — POST, GET, PUT, PATCH, DELETE
│   ├── test_objects_api.py          # GET requests — single & multiple objects
│   ├── test_headers_and_cookies.py  # Response headers and cookie capture
│   └── test_e2e_booking_lifecycle.py # Master E2E — complete booking journey
│
├── schemas/
│   ├── booking_response_schema.json  # POST booking response schema
│   ├── get_booking_schema.json       # GET booking response schema
│   ├── auth_response_schema.json     # Auth token response schema
│   └── object_response_schema.json   # Object API response schema
│
├── test_data/
│   ├── booking_data.json         # Booking creation data
│   ├── update_booking_data.json  # Full update data
│   ├── partial_update_data.json  # Partial update data
│   ├── auth_data.json            # Authentication credentials
│   └── object_data.json          # Object API expected data
│
├── reports/                    # Generated reports (git-ignored)
├── conftest.py                 # Shared session-scoped fixtures
├── pytest.ini                  # Global pytest configuration
├── requirements.txt            # All dependencies
├── .env                        # Environment variables (git-ignored)
└── .gitignore
```

---

## ✨ Key Features

### 1. Layered Architecture
Clean separation of concerns — config, utilities, tests, schemas, and data are all in dedicated layers. Tests never hardcode URLs, credentials, or file paths.

### 2. Reusable API Client
All HTTP operations go through a single `APIClient` class — GET, POST, PUT, PATCH, DELETE — with consistent error handling and response helpers.

### 3. Custom Assertion Helpers
Centralised `APIAssertions` class with meaningful failure messages. Every assertion tells you exactly what failed, what was expected, and what was received.

### 4. Full Authentication Coverage
Three authentication patterns implemented and tested:
- **Basic Authentication** — Base64 encoded credentials
- **Bearer Token** — GitHub API integration
- **Cookie Token** — Restful Booker token-based auth

### 5. JSON Schema Validation
Every API response is validated against a defined JSON schema — ensuring structural correctness beyond just value assertions.

### 6. Session-Scoped Fixtures
Auth tokens and booking IDs are generated once per session — no repeated setup overhead across tests.

### 7. Marker-Based Test Filtering
```
smoke      → 8 tests  — quick sanity check
regression → 25 tests — full validation suite
auth       → auth-specific tests
crud       → CRUD operation tests
schema     → schema validation tests
headers    → header validation tests
negative   → error scenario tests
```

---

## ⚙️ Installation

```bash
# Clone the repository
git clone https://github.com/ikechukwu05/PlaywrightFrameW.git
cd api_framework

# Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install Playwright
playwright install chromium

# Create reports directory
mkdir -p reports/allure-results

# Copy .env and configure
cp .env .env.local
# Edit .env with your GitHub token if needed
```

---

## ▶️ Running Tests

```bash
# Run smoke tests (quick sanity — 8 tests)
pytest -m smoke

# Run regression tests (full suite)
pytest -m regression

# Run auth tests only
pytest -m auth

# Run CRUD tests only
pytest -m crud

# Run schema validation tests
pytest -m schema

# Run negative tests
pytest -m negative

# Run E2E lifecycle test
pytest tests/test_e2e_booking_lifecycle.py

# Run everything
pytest
```

---

## 📊 Viewing Reports

### HTML Report
```bash
open reports/report.html
```

### Allure Report
```bash
# Install Allure CLI
brew install allure

# Serve interactive report
allure serve reports/allure-results
```

---

## 🧪 Test Coverage

| Test Suite | HTTP Methods | Count |
|-----------|-------------|-------|
| Authentication | POST, GET | 7 tests |
| Booking CRUD | POST, GET, PUT, PATCH, DELETE | 11 tests |
| Objects API | GET | 6 tests |
| Headers & Cookies | POST, GET | 5 tests |
| E2E Lifecycle | ALL | 1 test (10 steps) |

**Total: 30 tests covering all major HTTP methods and patterns**

---

## 👨🏾‍💻 Author

**Ikechukwu Innocent Udegbunam**
QA Automation Engineer | ISTQB Certified
📍 Southampton, England
🔗 [LinkedIn](https://www.linkedin.com/in/ikechukwu-udegbunam-86992168)
💻 [GitHub](https://github.com/ikechukwu05)

---

## 📄 License

Open source — available for review and reference.
