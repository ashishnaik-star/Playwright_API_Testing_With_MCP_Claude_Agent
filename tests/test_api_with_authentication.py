"""
Test suite for advanced API operations with authentication.
Tests complex workflows combining multiple HTTP methods with authentication.
"""

import json
import allure
import pytest
from playwright.sync_api import Playwright

import config
from utils.api_helpers import attach_json_to_allure


class TestAuthenticatedOperations:
    """Test cases for API operations requiring authentication."""

    @pytest.mark.smoke
    @pytest.mark.auth
    @pytest.mark.patch
    @allure.title("PATCH with Cookie Authentication")
    @allure.description("Test PATCH request with token-based cookie authentication - complete workflow")
    def test_patch_with_cookies(self, playwright: Playwright):
        """
        Test complete workflow with PATCH method using cookie authentication.

        Workflow:
            1. Generate authentication token via POST to /auth
            2. Create a new booking via POST to /booking
            3. Update booking via PATCH with token in cookie

        Expected:
            - Token generation: Status 200
            - Booking creation: Status 200
            - Booking update: Status 200
        """
        api_context = playwright.request.new_context()
        base_url = 'https://restful-booker.herokuapp.com'

        # Step 1: Generate token for authentication
        auth_url = f'{base_url}/auth'
        token_response = api_context.post(
            url=auth_url,
            data=config.token_generation
        )

        allure.attach(auth_url, name="Auth Endpoint", attachment_type="text/plain")
        attach_json_to_allure(config.token_generation, "Auth Credentials")

        assert token_response.status == 200, "Failed to generate authentication token"
        res_json = token_response.json()

        attach_json_to_allure(res_json, "Token Response")

        token_number = res_json['token']
        allure.attach(f"Token: {token_number}", name="Auth Token", attachment_type="text/plain")

        # Step 2: Create a new booking
        create_url = f'{base_url}/booking'
        booking_response = api_context.post(
            url=create_url,
            data=config.post_data_hiroku
        )

        allure.attach(create_url, name="Create Booking Endpoint", attachment_type="text/plain")
        attach_json_to_allure(config.post_data_hiroku, "Booking Data")

        assert booking_response.status == 200, "Failed to create booking"
        create_result = booking_response.json()

        attach_json_to_allure(create_result, "Create Booking Response")

        booking_id = create_result['bookingid']
        allure.attach(f"Booking ID: {booking_id}", name="Created Booking", attachment_type="text/plain")

        # Step 3: Update booking using PATCH with authentication
        update_url = f'{base_url}/booking/{booking_id}'
        update_response = api_context.patch(
            url=update_url,
            data=config.patch_data,
            headers={'Cookie': f'token={token_number}'}
        )

        allure.attach(update_url, name="Update Booking Endpoint", attachment_type="text/plain")
        attach_json_to_allure(config.patch_data, "Patch Data")
        allure.attach(f"token={token_number}", name="Cookie Header", attachment_type="text/plain")

        assert update_response.status == 200, "Failed to update booking with authentication"
        update_result = update_response.json()

        attach_json_to_allure(update_result, "Update Booking Response")

        # Verify the patch was successful
        assert 'booking' in update_result or 'firstname' in update_result, "Response does not contain booking data"
