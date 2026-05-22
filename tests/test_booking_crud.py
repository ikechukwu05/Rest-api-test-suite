"""
test_booking_crud.py — Booking CRUD Test Suite
Covers the complete lifecycle of a booking:
Create → Read → Update → Partial Update → Delete
All tests use shared session fixtures — no repeated setup.
"""
import pytest
from utils.assertions import APIAssertions
from utils.file_utils import read_schema
from config.config import ENDPOINTS, SCHEMAS


class TestBookingCRUD:
    """
    Complete CRUD test suite for the Restful Booker API.
    Tests are ordered to follow the natural booking lifecycle.
    """

    assert_ = APIAssertions()

    # ── CREATE — POST /booking ─────────────────────────────────────

    @pytest.mark.smoke
    @pytest.mark.crud
    def test_create_booking_returns_200(self, api_client, booking_data):
        """Verify booking creation returns 200 with bookingid."""
        response = api_client.post(ENDPOINTS["booking"], data=booking_data)

        self.assert_.assert_status_code(response, 200)
        body = response.json()
        self.assert_.assert_key_exists(body, "bookingid")
        self.assert_.assert_key_exists(body, "booking")
        assert isinstance(body["bookingid"], int), "bookingid should be an integer"
        print(f"✅ Booking created — ID: {body['bookingid']}")

    @pytest.mark.regression
    @pytest.mark.crud
    @pytest.mark.schema
    def test_create_booking_schema_validation(self, api_client, booking_data):
        """Verify booking creation response matches JSON schema."""
        response = api_client.post(ENDPOINTS["booking"], data=booking_data)
        body = response.json()
        schema = read_schema(SCHEMAS["booking_response"])

        self.assert_.assert_status_code(response, 200)
        self.assert_.assert_schema(body, schema)

    @pytest.mark.regression
    @pytest.mark.crud
    def test_create_booking_data_matches_input(self, api_client, booking_data):
        """Verify all booking fields match the input data."""
        response = api_client.post(ENDPOINTS["booking"], data=booking_data)
        body = response.json()
        booking = body["booking"]

        self.assert_.assert_status_code(response, 200)
        self.assert_.assert_value_equals(booking, "firstname", booking_data["firstname"])
        self.assert_.assert_value_equals(booking, "lastname", booking_data["lastname"])
        self.assert_.assert_value_equals(booking, "totalprice", booking_data["totalprice"])
        self.assert_.assert_value_equals(booking, "depositpaid", booking_data["depositpaid"])
        self.assert_.assert_value_equals(booking, "additionalneeds", booking_data["additionalneeds"])
        assert booking["bookingdates"]["checkin"] == booking_data["bookingdates"]["checkin"]
        assert booking["bookingdates"]["checkout"] == booking_data["bookingdates"]["checkout"]
        print("✅ All booking fields match input data")

    # ── READ — GET /booking/{id} ───────────────────────────────────

    @pytest.mark.smoke
    @pytest.mark.crud
    def test_get_booking_by_id_returns_200(self, api_client, created_booking_id, booking_data):
        """Verify GET booking by ID returns correct booking data."""
        url = ENDPOINTS["booking_by_id"].format(booking_id=created_booking_id)
        response = api_client.get(url)

        self.assert_.assert_status_code(response, 200)
        body = response.json()
        self.assert_.assert_value_equals(body, "firstname", booking_data["firstname"])
        self.assert_.assert_value_equals(body, "lastname", booking_data["lastname"])
        print(f"✅ Booking {created_booking_id} retrieved successfully")

    @pytest.mark.regression
    @pytest.mark.crud
    @pytest.mark.schema
    def test_get_booking_schema_validation(self, api_client, created_booking_id):
        """Verify GET booking response matches JSON schema."""
        url = ENDPOINTS["booking_by_id"].format(booking_id=created_booking_id)
        response = api_client.get(url)
        body = response.json()
        schema = read_schema(SCHEMAS["get_booking_schema"])

        self.assert_.assert_status_code(response, 200)
        self.assert_.assert_schema(body, schema)

    @pytest.mark.regression
    @pytest.mark.crud
    @pytest.mark.negative
    def test_get_nonexistent_booking_returns_404(self, api_client):
        """Verify GET request for non-existent booking returns 404."""
        url = ENDPOINTS["booking_by_id"].format(booking_id=999999999)
        response = api_client.get(url)

        self.assert_.assert_status_code(response, 404)
        print("✅ Non-existent booking correctly returns 404")

    # ── READ ALL — GET /booking ────────────────────────────────────

    @pytest.mark.smoke
    @pytest.mark.crud
    def test_get_all_bookings_returns_200(self, api_client):
        """Verify GET all bookings returns a non-empty list."""
        response = api_client.get(ENDPOINTS["booking"])

        self.assert_.assert_status_code(response, 200)
        body = response.json()
        self.assert_.assert_list_not_empty(body, "Bookings")

    @pytest.mark.regression
    @pytest.mark.crud
    def test_get_all_bookings_contains_created_booking(self, api_client, created_booking_id):
        """Verify the created booking appears in the full list."""
        response = api_client.get(ENDPOINTS["booking"])
        body = response.json()

        self.assert_.assert_status_code(response, 200)
        self.assert_.assert_id_in_list(body, created_booking_id)

    @pytest.mark.regression
    @pytest.mark.crud
    def test_filter_bookings_by_name(self, api_client, booking_data):
        """Verify filtering bookings by firstname and lastname works."""
        params = {
            "firstname": booking_data["firstname"],
            "lastname": booking_data["lastname"]
        }
        response = api_client.get(ENDPOINTS["booking"], params=params)

        self.assert_.assert_status_code(response, 200)
        body = response.json()
        self.assert_.assert_list_not_empty(body, "Filtered bookings")
        print(f"✅ Found {len(body)} bookings matching name filter")

    @pytest.mark.regression
    @pytest.mark.crud
    def test_filter_bookings_by_dates(self, api_client, booking_data):
        """Verify filtering bookings by check-in and check-out dates works."""
        params = {
            "checkin": booking_data["bookingdates"]["checkin"],
            "checkout": booking_data["bookingdates"]["checkout"]
        }
        response = api_client.get(ENDPOINTS["booking"], params=params)

        self.assert_.assert_status_code(response, 200)
        body = response.json()
        self.assert_.assert_list_not_empty(body, "Date-filtered bookings")
        print(f"✅ Found {len(body)} bookings matching date filter")

    # ── UPDATE — PUT /booking/{id} ─────────────────────────────────

    @pytest.mark.regression
    @pytest.mark.crud
    def test_full_update_booking_returns_200(self, api_client, created_booking_id,
                                              update_booking_data, auth_headers):
        """Verify full booking update (PUT) returns 200 with updated data."""
        url = ENDPOINTS["booking_by_id"].format(booking_id=created_booking_id)
        response = api_client.put(url, data=update_booking_data, headers=auth_headers)

        self.assert_.assert_status_code(response, 200)
        body = response.json()
        self.assert_.assert_value_equals(body, "firstname", update_booking_data["firstname"])
        self.assert_.assert_value_equals(body, "lastname", update_booking_data["lastname"])
        self.assert_.assert_value_equals(body, "totalprice", update_booking_data["totalprice"])
        print(f"✅ Booking {created_booking_id} fully updated")

    # ── PARTIAL UPDATE — PATCH /booking/{id} ──────────────────────

    @pytest.mark.regression
    @pytest.mark.crud
    def test_partial_update_booking_returns_200(self, api_client, created_booking_id,
                                                 partial_update_data, auth_headers):
        """Verify partial booking update (PATCH) updates only specified fields."""
        url = ENDPOINTS["booking_by_id"].format(booking_id=created_booking_id)
        response = api_client.patch(url, data=partial_update_data, headers=auth_headers)

        self.assert_.assert_status_code(response, 200)
        body = response.json()

        # Verify only the patched field changed
        for key, value in partial_update_data.items():
            self.assert_.assert_value_equals(body, key, value)
        print(f"✅ Booking {created_booking_id} partially updated: {partial_update_data}")

    # ── DELETE — DELETE /booking/{id} ─────────────────────────────

    @pytest.mark.regression
    @pytest.mark.crud
    def test_delete_booking_returns_201(self, api_client, auth_headers, booking_data):
        """Verify booking deletion returns 201 and booking no longer exists."""
        # Create a fresh booking specifically for deletion
        create_response = api_client.post(ENDPOINTS["booking"], data=booking_data)
        assert create_response.status == 200
        delete_id = create_response.json()["bookingid"]

        # Delete the booking
        url = ENDPOINTS["booking_by_id"].format(booking_id=delete_id)
        delete_response = api_client.delete(url, headers=auth_headers)
        self.assert_.assert_status_code(delete_response, 201)

        # Verify it no longer exists
        get_response = api_client.get(url)
        self.assert_.assert_status_code(get_response, 404)
        print(f"✅ Booking {delete_id} deleted and confirmed gone")
