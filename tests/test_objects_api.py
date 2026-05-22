"""
test_objects_api.py — Objects API Test Suite
Tests the restful-api.dev public API.
Covers single object, multiple objects, and field-level assertions.
"""
import pytest
from utils.assertions import APIAssertions
from utils.file_utils import read_schema
from config.config import ENDPOINTS, SCHEMAS


class TestObjectsAPI:
    """
    Test suite for the restful-api.dev Objects API.
    Demonstrates GET requests with field-level validation.
    """

    assert_ = APIAssertions()

    # ── GET Single Object ──────────────────────────────────────────

    @pytest.mark.smoke
    @pytest.mark.crud
    def test_get_object_by_id_returns_200(self, api_client, object_data):
        """Verify GET object by ID returns correct data."""
        url = ENDPOINTS["object_by_id"].format(object_id="7")
        response = api_client.get(url)

        self.assert_.assert_status_code(response, 200)
        body = response.json()
        self.assert_.assert_key_exists(body, "id")
        self.assert_.assert_key_exists(body, "name")
        self.assert_.assert_key_exists(body, "data")
        print(f"✅ Object retrieved: {body['name']}")

    @pytest.mark.regression
    @pytest.mark.crud
    def test_get_object_field_assertions(self, api_client, object_data):
        """Verify all fields in the object response match expected values."""
        url = ENDPOINTS["object_by_id"].format(object_id="7")
        response = api_client.get(url)
        body = response.json()

        self.assert_.assert_status_code(response, 200)
        self.assert_.assert_value_equals(body, "id", object_data["id"])
        self.assert_.assert_value_equals(body, "name", object_data["name"])
        assert body["data"]["price"] == object_data["data"]["price"]
        assert body["data"]["year"] == object_data["data"]["year"]
        assert body["data"]["CPU model"] == object_data["data"]["CPU model"]
        assert body["data"]["Hard disk size"] == object_data["data"]["Hard disk size"]
        print("✅ All object fields match expected values")

    @pytest.mark.regression
    @pytest.mark.crud
    @pytest.mark.schema
    def test_get_object_schema_validation(self, api_client):
        """Verify GET object response matches JSON schema."""
        url = ENDPOINTS["object_by_id"].format(object_id="7")
        response = api_client.get(url)
        body = response.json()
        schema = read_schema(SCHEMAS["object_response"])

        self.assert_.assert_status_code(response, 200)
        self.assert_.assert_schema(body, schema)

    @pytest.mark.regression
    @pytest.mark.crud
    def test_get_object_price_is_correct_type(self, api_client):
        """Verify price field is a float/number type."""
        url = ENDPOINTS["object_by_id"].format(object_id="7")
        response = api_client.get(url)
        body = response.json()

        self.assert_.assert_status_code(response, 200)
        price = body["data"]["price"]
        assert isinstance(price, (int, float)), \
            f"Price should be numeric, got {type(price).__name__}"
        print(f"✅ Price is numeric: {price}")

    # ── GET Multiple Objects ───────────────────────────────────────

    @pytest.mark.smoke
    @pytest.mark.crud
    def test_get_multiple_objects_returns_list(self, api_client):
        """Verify GET multiple objects by IDs returns a list."""
        # restful-api.dev requires comma-separated or repeated params
        # Use URL directly with query string format
        url = f"{ENDPOINTS['objects']}?id=3&id=5&id=10"
        response = api_client.get(url)

        self.assert_.assert_status_code(response, 200)
        body = response.json()
        # API may return empty for some IDs — verify it's a list
        assert isinstance(body, list), "Response should be a list"
        print(f" Multiple objects endpoint returned {len(body)} item(s)")

    @pytest.mark.regression
    @pytest.mark.crud
    def test_get_all_objects_returns_list(self, api_client):
        """Verify GET all objects returns a non-empty list."""
        response = api_client.get(ENDPOINTS["objects"])

        self.assert_.assert_status_code(response, 200)
        body = response.json()
        self.assert_.assert_list_not_empty(body, "All objects")
        print(f"✅ Total objects available: {len(body)}")

    # ── Negative Tests ─────────────────────────────────────────────

    @pytest.mark.regression
    @pytest.mark.negative
    def test_get_nonexistent_object_returns_404(self, api_client):
        """Verify GET request for non-existent object returns 404."""
        url = ENDPOINTS["object_by_id"].format(object_id="999999")
        response = api_client.get(url)

        self.assert_.assert_status_code(response, 404)
        print("✅ Non-existent object correctly returns 404")
