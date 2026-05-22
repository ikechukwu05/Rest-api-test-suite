"""
api_client.py — Reusable API Client
Wraps Playwright's request context with clean helper methods.
All API calls go through this client — never directly in tests.
"""
import json
from typing import Any
from playwright.sync_api import APIRequestContext


class APIClient:
    """
    Central API client that wraps Playwright's request context.
    Provides clean, consistent methods for all HTTP operations.
    """

    def __init__(self, request_context: APIRequestContext):
        self.request = request_context

    # ── GET ────────────────────────────────────────────────────────
    def get(self, url: str, params: dict = None, headers: dict = None):
        """Send a GET request and return the response."""
        kwargs = {}
        if params:
            kwargs["params"] = params
        if headers:
            kwargs["headers"] = headers
        return self.request.get(url, **kwargs)

    # ── POST ───────────────────────────────────────────────────────
    def post(self, url: str, data: dict = None, headers: dict = None):
        """Send a POST request and return the response."""
        kwargs = {}
        if data:
            kwargs["data"] = data
        if headers:
            kwargs["headers"] = headers
        return self.request.post(url, **kwargs)

    # ── PUT ────────────────────────────────────────────────────────
    def put(self, url: str, data: dict = None, headers: dict = None):
        """Send a PUT request and return the response."""
        kwargs = {}
        if data:
            kwargs["data"] = data
        if headers:
            kwargs["headers"] = headers
        return self.request.put(url, **kwargs)

    # ── PATCH ──────────────────────────────────────────────────────
    def patch(self, url: str, data: dict = None, headers: dict = None):
        """Send a PATCH request and return the response."""
        kwargs = {}
        if data:
            kwargs["data"] = json.dumps(data)
        if headers:
            kwargs["headers"] = headers
        return self.request.fetch(
            url,
            method="PATCH",
            data=json.dumps(data) if data else None,
            headers={**(headers or {}), "Content-Type": "application/json"}
        )

    # ── DELETE ─────────────────────────────────────────────────────
    def delete(self, url: str, headers: dict = None):
        """Send a DELETE request and return the response."""
        kwargs = {}
        if headers:
            kwargs["headers"] = headers
        return self.request.delete(url, **kwargs)

    # ── Helper: Get response body as JSON ──────────────────────────
    @staticmethod
    def get_json(response) -> dict:
        """Parse response body as JSON dictionary."""
        return response.json()

    # ── Helper: Get response headers ───────────────────────────────
    @staticmethod
    def get_headers(response) -> dict:
        """Return response headers as dictionary."""
        return response.headers

    # ── Helper: Get cookies ────────────────────────────────────────
    def get_cookies(self) -> list:
        """Return all cookies from the current request context."""
        return self.request.storage_state()["cookies"]

    # ── Helper: Print formatted response ──────────────────────────
    @staticmethod
    def print_response(response, label: str = "Response"):
        """Print formatted response for debugging."""
        print(f"\n{'='*50}")
        print(f"{label}")
        print(f"Status: {response.status}")
        try:
            body = response.json()
            print(f"Body: {json.dumps(body, indent=4)}")
        except Exception:
            print(f"Body: {response.text()}")
        print(f"{'='*50}\n")
