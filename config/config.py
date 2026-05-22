"""
config.py — Centralised Configuration
All environment variables and constants are loaded here.
Tests never hardcode URLs, credentials, or paths.
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# ── Project Paths ──────────────────────────────────────────────────
ROOT_DIR = Path(__file__).resolve().parent.parent
TEST_DATA_DIR = ROOT_DIR / "test_data"
SCHEMAS_DIR = ROOT_DIR / "schemas"
REPORTS_DIR = ROOT_DIR / "reports"

# ── API Base URLs ──────────────────────────────────────────────────
BASE_URL = os.getenv("BASE_URL", "https://restful-booker.herokuapp.com")
RESTFUL_API_BASE_URL = os.getenv("RESTFUL_API_BASE_URL", "https://api.restful-api.dev")
HTTPBIN_BASE_URL = os.getenv("HTTPBIN_BASE_URL", "https://httpbin.org")
GITHUB_API_URL = os.getenv("GITHUB_API_URL", "https://api.github.com")

# ── Credentials ────────────────────────────────────────────────────
AUTH_USERNAME = os.getenv("AUTH_USERNAME", "admin")
AUTH_PASSWORD = os.getenv("AUTH_PASSWORD", "password123")
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "")

# ── API Endpoints ──────────────────────────────────────────────────
ENDPOINTS = {
    "auth": f"{BASE_URL}/auth",
    "booking": f"{BASE_URL}/booking",
    "booking_by_id": f"{BASE_URL}/booking/{{booking_id}}",
    "objects": f"{RESTFUL_API_BASE_URL}/objects",
    "object_by_id": f"{RESTFUL_API_BASE_URL}/objects/{{object_id}}",
    "basic_auth": f"{HTTPBIN_BASE_URL}/basic-auth/{{username}}/{{password}}",
    "bearer_auth": f"{GITHUB_API_URL}/user",
}

# ── Test Data File Paths ───────────────────────────────────────────
TEST_DATA = {
    "booking": str(TEST_DATA_DIR / "booking_data.json"),
    "update_booking": str(TEST_DATA_DIR / "update_booking_data.json"),
    "partial_update": str(TEST_DATA_DIR / "partial_update_data.json"),
    "auth": str(TEST_DATA_DIR / "auth_data.json"),
    "object": str(TEST_DATA_DIR / "object_data.json"),
}

# ── Schema File Paths ──────────────────────────────────────────────
SCHEMAS = {
    "booking_response": str(SCHEMAS_DIR / "booking_response_schema.json"),
    "get_booking_schema": str(SCHEMAS_DIR / "get_booking_schema.json"),
    "auth_response": str(SCHEMAS_DIR / "auth_response_schema.json"),
    "object_response": str(SCHEMAS_DIR / "object_response_schema.json"),
}
