"""
conftest.py — Shared Fixtures
All shared pytest fixtures used across the entire test suite.
"""
import pytest
from playwright.sync_api import Playwright
from utils.api_client import APIClient
from utils.auth_helper import AuthHelper
from utils.file_utils import read_json
from config.config import TEST_DATA, ENDPOINTS


# ── Session-Scoped Request Context ────────────────────────────────
@pytest.fixture(scope="session")
def request_context(playwright: Playwright):
    """
    Session-scoped Playwright request context.
    Shared across all tests in the session for performance.
    """
    context = playwright.request.new_context()
    yield context
    context.dispose()


# ── API Client Fixture ─────────────────────────────────────────────
@pytest.fixture(scope="session")
def api_client(request_context):
    """
    Session-scoped API client wrapping the request context.
    Use this in all tests instead of request_context directly.
    """
    return APIClient(request_context)


# ── Auth Token Fixture ─────────────────────────────────────────────
@pytest.fixture(scope="session")
def auth_token(api_client):
    """
    Session-scoped auth token.
    Generated once and reused across all tests that need it.
    """
    return AuthHelper.generate_booking_token(api_client)


# ── Auth Headers Fixture ───────────────────────────────────────────
@pytest.fixture(scope="session")
def auth_headers(auth_token):
    """
    Session-scoped cookie auth headers using the generated token.
    """
    return AuthHelper.get_cookie_auth_header(auth_token)


# ── Booking Data Fixture ───────────────────────────────────────────
@pytest.fixture(scope="session")
def booking_data():
    """Load booking creation test data from JSON file."""
    return read_json(TEST_DATA["booking"])


# ── Update Booking Data Fixture ────────────────────────────────────
@pytest.fixture(scope="session")
def update_booking_data():
    """Load booking update test data from JSON file."""
    return read_json(TEST_DATA["update_booking"])


# ── Partial Update Data Fixture ────────────────────────────────────
@pytest.fixture(scope="session")
def partial_update_data():
    """Load partial update test data from JSON file."""
    return read_json(TEST_DATA["partial_update"])


# ── Object Data Fixture ────────────────────────────────────────────
@pytest.fixture(scope="session")
def object_data():
    """Load restful-api.dev object test data from JSON file."""
    return read_json(TEST_DATA["object"])


# ── Created Booking ID Fixture ─────────────────────────────────────
@pytest.fixture(scope="session")
def created_booking_id(api_client, booking_data):
    """
    Creates a booking once at session start.
    Returns the booking_id for use across multiple tests.
    This avoids creating a new booking in every test.
    """
    response = api_client.post(ENDPOINTS["booking"], data=booking_data)
    assert response.status == 200, f"Booking creation failed: {response.status}"
    body = response.json()
    booking_id = body["bookingid"]
    print(f"\n✅ Session booking created — ID: {booking_id}")
    return booking_id
