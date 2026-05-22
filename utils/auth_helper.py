"""
auth_helper.py — Authentication Utilities
Handles all authentication types: Basic, Bearer, Token.
"""
import base64
from config.config import AUTH_USERNAME, AUTH_PASSWORD, GITHUB_TOKEN, ENDPOINTS
from utils.api_client import APIClient


class AuthHelper:
    """
    Centralised authentication helper.
    Supports Basic Auth, Bearer Token, and Cookie Token auth.
    """

    @staticmethod
    def get_basic_auth_header(username: str, password: str) -> dict:
        """Generate Basic Authentication header."""
        credential = base64.b64encode(
            f"{username}:{password}".encode("utf-8")
        ).decode("utf-8")
        return {"Authorization": f"Basic {credential}"}

    @staticmethod
    def get_bearer_token_header(token: str) -> dict:
        """Generate Bearer Token Authentication header."""
        return {"Authorization": f"Bearer {token}"}

    @staticmethod
    def get_cookie_auth_header(token: str) -> dict:
        """Generate Cookie-based Authentication header."""
        return {"cookie": f"token={token}"}

    @staticmethod
    def generate_booking_token(api_client: APIClient) -> str:
        """
        Authenticate with the booking API and return the token.
        This is the primary auth method for restful-booker.
        """
        auth_data = {
            "username": AUTH_USERNAME,
            "password": AUTH_PASSWORD
        }
        response = api_client.post(ENDPOINTS["auth"], data=auth_data)
        assert response.status == 200, f"Auth failed with status {response.status}"
        body = response.json()
        assert "token" in body, "Token not found in auth response"
        token = body["token"]
        print(f"✅ Auth token generated: {token[:8]}...")
        return token
