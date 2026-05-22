"""
assertions.py — Custom Assertion Helpers
Centralised, reusable assertions for API responses.
Makes test code cleaner and error messages more meaningful.
"""
import json
from jsonschema import validate, ValidationError


class APIAssertions:
    """
    Custom assertion helpers for API testing.
    All assertions print clear failure messages.
    """

    # ── Status Code Assertions ─────────────────────────────────────
    @staticmethod
    def assert_status_code(response, expected_code: int):
        """Assert response status code matches expected."""
        actual = response.status
        assert actual == expected_code, (
            f"\n❌ Status Code Mismatch!"
            f"\n   Expected: {expected_code}"
            f"\n   Actual:   {actual}"
            f"\n   URL:      {response.url}"
        )
        print(f"✅ Status code {actual} — as expected")

    # ── Response Body Assertions ───────────────────────────────────
    @staticmethod
    def assert_key_exists(response_body: dict, key: str):
        """Assert a key exists in the response body."""
        assert key in response_body, (
            f"\n❌ Key Not Found!"
            f"\n   Expected key: '{key}'"
            f"\n   Available keys: {list(response_body.keys())}"
        )
        print(f"✅ Key '{key}' exists in response")

    @staticmethod
    def assert_value_equals(response_body: dict, key: str, expected_value):
        """Assert a specific key has the expected value."""
        actual = response_body.get(key)
        assert actual == expected_value, (
            f"\n❌ Value Mismatch for key '{key}'!"
            f"\n   Expected: {expected_value}"
            f"\n   Actual:   {actual}"
        )
        print(f"✅ '{key}' = '{actual}' — as expected")

    @staticmethod
    def assert_response_equals(response_body: dict, expected_body: dict):
        """Assert full response body matches expected."""
        assert response_body == expected_body, (
            f"\n❌ Response Body Mismatch!"
            f"\n   Expected: {json.dumps(expected_body, indent=2)}"
            f"\n   Actual:   {json.dumps(response_body, indent=2)}"
        )
        print("✅ Response body matches expected")

    @staticmethod
    def assert_response_contains_text(response_body: dict, text: str):
        """Assert response body contains specific text."""
        body_str = json.dumps(response_body)
        assert text in body_str, (
            f"\n❌ Text Not Found in Response!"
            f"\n   Looking for: '{text}'"
            f"\n   Response:    {body_str[:200]}..."
        )
        print(f"✅ Text '{text}' found in response")

    # ── Header Assertions ──────────────────────────────────────────
    @staticmethod
    def assert_header_exists(headers: dict, header_name: str):
        """Assert a specific header exists in the response."""
        assert header_name in headers, (
            f"\n❌ Header Not Found!"
            f"\n   Expected header: '{header_name}'"
            f"\n   Available headers: {list(headers.keys())}"
        )
        print(f"✅ Header '{header_name}' exists")

    @staticmethod
    def assert_content_type(headers: dict, expected_type: str):
        """Assert the Content-Type header matches expected."""
        actual = headers.get("content-type", "")
        assert expected_type in actual, (
            f"\n❌ Content-Type Mismatch!"
            f"\n   Expected: '{expected_type}'"
            f"\n   Actual:   '{actual}'"
        )
        print(f"✅ Content-Type '{actual}' — as expected")

    # ── Schema Assertions ──────────────────────────────────────────
    @staticmethod
    def assert_schema(response_body: dict, schema: dict):
        """Assert response body matches JSON schema."""
        try:
            validate(instance=response_body, schema=schema)
            print("✅ Schema validation passed")
        except ValidationError as e:
            raise AssertionError(
                f"\n❌ Schema Validation Failed!"
                f"\n   Error: {e.message}"
                f"\n   Path:  {list(e.path)}"
            )

    # ── List Assertions ────────────────────────────────────────────
    @staticmethod
    def assert_list_not_empty(response_body: list, label: str = "Response"):
        """Assert response is a non-empty list."""
        assert isinstance(response_body, list), (
            f"\n❌ Expected a list but got {type(response_body).__name__}"
        )
        assert len(response_body) > 0, (
            f"\n❌ {label} list is empty!"
        )
        print(f"✅ {label} contains {len(response_body)} items")

    @staticmethod
    def assert_id_in_list(response_list: list, booking_id: int):
        """Assert a specific booking ID exists in the list."""
        ids = [item.get("bookingid") for item in response_list]
        assert booking_id in ids, (
            f"\n❌ Booking ID {booking_id} not found in list!"
            f"\n   Available IDs: {ids[:10]}..."
        )
        print(f"✅ Booking ID {booking_id} found in list")
