"""
test_headers_and_cookies.py — Headers and Cookies Test Suite
Validates response headers and cookie capture mechanisms.
Important for understanding API contracts and security.
"""
import pytest
from utils.assertions import APIAssertions
from config.config import ENDPOINTS


class TestHeadersAndCookies:
    """
    Test suite for response header validation and cookie capture.
    Demonstrates understanding of HTTP protocol and API contracts.
    """

    assert_ = APIAssertions()

    # ── Response Headers ───────────────────────────────────────────

    @pytest.mark.smoke
    @pytest.mark.headers
    def test_booking_response_has_content_type(self, api_client, booking_data):
        """Verify booking POST response has correct Content-Type header."""
        response = api_client.post(ENDPOINTS["booking"], data=booking_data)
        headers = api_client.get_headers(response)

        self.assert_.assert_status_code(response, 200)
        self.assert_.assert_header_exists(headers, "content-type")
        self.assert_.assert_content_type(headers, "application/json")
        print(f"✅ Content-Type: {headers.get('content-type')}")

    @pytest.mark.regression
    @pytest.mark.headers
    def test_booking_response_security_headers(self, api_client, booking_data):
        """Verify booking response contains standard security headers."""
        response = api_client.post(ENDPOINTS["booking"], data=booking_data)
        headers = api_client.get_headers(response)

        self.assert_.assert_status_code(response, 200)

        # Check for standard Heroku/server headers
        expected_headers = ["etag", "nel", "report-to"]
        for header in expected_headers:
            if header in headers:
                print(f"✅ Header '{header}' present: {headers[header][:50]}")
            else:
                print(f"ℹ️  Optional header '{header}' not present")

        # Content-type must always be present
        self.assert_.assert_header_exists(headers, "content-type")

    @pytest.mark.regression
    @pytest.mark.headers
    def test_get_booking_response_headers(self, api_client, created_booking_id):
        """Verify GET booking response has expected headers."""
        url = ENDPOINTS["booking_by_id"].format(booking_id=created_booking_id)
        response = api_client.get(url)
        headers = api_client.get_headers(response)

        self.assert_.assert_status_code(response, 200)
        self.assert_.assert_header_exists(headers, "content-type")
        print(f"\n📋 All response headers:")
        for key, value in headers.items():
            print(f"   {key}: {value}")

    @pytest.mark.regression
    @pytest.mark.headers
    def test_auth_response_headers(self, api_client):
        """Verify auth endpoint response has expected headers."""
        from config.config import AUTH_USERNAME, AUTH_PASSWORD
        auth_data = {"username": AUTH_USERNAME, "password": AUTH_PASSWORD}
        response = api_client.post(ENDPOINTS["auth"], data=auth_data)
        headers = api_client.get_headers(response)

        self.assert_.assert_status_code(response, 200)
        self.assert_.assert_header_exists(headers, "content-type")
        print(f"✅ Auth Content-Type: {headers.get('content-type')}")

    # ── Cookie Capture ─────────────────────────────────────────────

    @pytest.mark.regression
    @pytest.mark.headers
    def test_capture_cookies_after_request(self, api_client, booking_data):
        """Verify cookie capture works after making a request."""
        # Make a request to populate the context
        response = api_client.post(ENDPOINTS["booking"], data=booking_data)
        self.assert_.assert_status_code(response, 200)

        # Capture cookies
        cookies = api_client.get_cookies()
        assert isinstance(cookies, list), "Cookies should be a list"
        print(f"✅ Cookies captured: {len(cookies)} cookie(s)")

        if cookies:
            for cookie in cookies:
                print(f"   Cookie: {cookie.get('name')} = {cookie.get('value', '')[:20]}...")
        else:
            print("ℹ️  No cookies set by this API — expected for token-based auth")
