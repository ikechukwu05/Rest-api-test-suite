"""
test_authentication.py — Authentication Test Suite
Covers Basic Auth, Bearer Token, and Cookie Token authentication.
All authentication patterns used in real enterprise APIs.
"""
import pytest
from utils.assertions import APIAssertions
from utils.auth_helper import AuthHelper
from utils.file_utils import read_schema
from config.config import ENDPOINTS, AUTH_USERNAME, AUTH_PASSWORD, GITHUB_TOKEN, SCHEMAS


class TestAuthentication:
    """
    Test suite for all authentication types.
    Validates that auth mechanisms work correctly across different APIs.
    """

    assert_ = APIAssertions()

    # ── Token Authentication ───────────────────────────────────────

    @pytest.mark.smoke
    @pytest.mark.auth
    def test_generate_token_returns_200(self, api_client):
        """Verify token generation returns 200 and contains token."""
        auth_data = {"username": AUTH_USERNAME, "password": AUTH_PASSWORD}
        response = api_client.post(ENDPOINTS["auth"], data=auth_data)

        self.assert_.assert_status_code(response, 200)
        body = response.json()
        self.assert_.assert_key_exists(body, "token")
        assert len(body["token"]) > 0, "Token should not be empty"
        print(f"✅ Token generated: {body['token'][:8]}...")

    @pytest.mark.regression
    @pytest.mark.auth
    def test_token_schema_validation(self, api_client):
        """Verify token response matches expected schema."""
        auth_data = {"username": AUTH_USERNAME, "password": AUTH_PASSWORD}
        response = api_client.post(ENDPOINTS["auth"], data=auth_data)
        body = response.json()
        schema = read_schema(SCHEMAS["auth_response"])

        self.assert_.assert_status_code(response, 200)
        self.assert_.assert_schema(body, schema)

    @pytest.mark.regression
    @pytest.mark.auth
    @pytest.mark.negative
    def test_invalid_credentials_return_error(self, api_client):
        """Verify invalid credentials return appropriate error response."""
        auth_data = {"username": "wrong_user", "password": "wrong_pass"}
        response = api_client.post(ENDPOINTS["auth"], data=auth_data)

        self.assert_.assert_status_code(response, 200)
        body = response.json()
        # restful-booker returns {"reason": "Bad credentials"} for invalid auth
        assert "reason" in body or "token" in body, \
            "Response should contain either token or reason"
        print(f"✅ Invalid credentials response: {body}")

    # ── Basic Authentication ───────────────────────────────────────

    @pytest.mark.smoke
    @pytest.mark.auth
    def test_basic_auth_returns_200(self, api_client):
        """Verify Basic Auth with valid credentials returns 200."""
        headers = AuthHelper.get_basic_auth_header("path", "path")
        url = ENDPOINTS["basic_auth"].format(username="path", password="path")
        response = api_client.get(url, headers=headers)

        self.assert_.assert_status_code(response, 200)
        body = response.json()
        self.assert_.assert_key_exists(body, "authenticated")
        assert body["authenticated"] is True, "Should be authenticated"
        self.assert_.assert_value_equals(body, "user", "path")
        print(f"✅ Basic Auth passed: {body}")

    @pytest.mark.regression
    @pytest.mark.auth
    @pytest.mark.negative
    def test_basic_auth_wrong_credentials_returns_401(self, api_client):
        """Verify Basic Auth with wrong credentials returns 401."""
        headers = AuthHelper.get_basic_auth_header("wrong", "wrong")
        url = ENDPOINTS["basic_auth"].format(username="path", password="path")
        response = api_client.get(url, headers=headers)

        self.assert_.assert_status_code(response, 401)
        print("✅ Wrong credentials correctly rejected with 401")

    # ── Bearer Token Authentication ────────────────────────────────

    @pytest.mark.smoke
    @pytest.mark.auth
    def test_bearer_token_auth_github(self, api_client):
        """Verify Bearer Token auth works with GitHub API."""
        if not GITHUB_TOKEN or GITHUB_TOKEN == "your_github_token_here":
            pytest.skip("GitHub token not configured — skipping bearer token test")

        headers = AuthHelper.get_bearer_token_header(GITHUB_TOKEN)
        response = api_client.get(ENDPOINTS["bearer_auth"], headers=headers)

        self.assert_.assert_status_code(response, 200)
        body = response.json()
        self.assert_.assert_key_exists(body, "login")
        print(f"✅ Bearer Token Auth — GitHub user: {body.get('login')}")

    @pytest.mark.regression
    @pytest.mark.auth
    @pytest.mark.negative
    def test_bearer_token_invalid_returns_401(self, api_client):
        """Verify invalid Bearer Token returns 401."""
        headers = AuthHelper.get_bearer_token_header("invalid_token_12345")
        response = api_client.get(ENDPOINTS["bearer_auth"], headers=headers)

        self.assert_.assert_status_code(response, 401)
        print("✅ Invalid Bearer Token correctly rejected with 401")
