"""
Test suite for basic API methods (GET, POST, PUT, DELETE).
Tests CRUD operations against the test API.
"""

import json
import allure
import pytest
from playwright.sync_api import Playwright

import config
from utils.api_helpers import attach_json_to_allure


class TestGetMethods:
    """Test cases for GET requests."""

    @pytest.mark.smoke
    @pytest.mark.api
    @pytest.mark.get
    @allure.title("Get all users")
    @allure.description("Test GET method to fetch list of users")
    def test_get_method(self, playwright: Playwright):
        """
        Test basic GET request to retrieve all users.

        Expected:
            - Status code: 200
            - Response contains paginated data with user information
        """
        api_context = playwright.request.new_context()
        api_response = api_context.get(config.base_url + '/users')

        # Attach request details to allure
        allure.attach(config.base_url + '/users', name="Request URL", attachment_type="text/plain")

        # Assertions
        assert api_response.status == 200, "Expected status 200 for GET /users"
        response_json = api_response.json()

        # Attach response to allure
        attach_json_to_allure(response_json, "Response")

        # Validate response structure
        assert 'page' in response_json
        assert 'per_page' in response_json
        assert 'total' in response_json
        assert 'total_pages' in response_json
        assert 'data' in response_json
        assert len(response_json['data']) > 0, "Expected at least one user in response"

        # Validate user data structure
        user = response_json['data'][0]
        assert 'email' in user
        assert 'avatar' in user

    @pytest.mark.smoke
    @pytest.mark.api
    @pytest.mark.get
    @allure.title("Get user by ID")
    @allure.description("Test GET method to fetch specific user details")
    def test_get_with_id(self, playwright: Playwright):
        """
        Test GET request with user ID parameter.

        Expected:
            - Status code: 200
            - Response contains specific user data matching the ID
        """
        user_id = 2
        api_context = playwright.request.new_context()
        url = config.base_url + f'/users/{user_id}'
        api_response = api_context.get(url)

        allure.attach(url, name="Request URL", attachment_type="text/plain")

        assert api_response.status == 200, f"Expected status 200 for GET /users/{user_id}"
        response_json = api_response.json()

        attach_json_to_allure(response_json, "Response")

        assert response_json['data']['id'] == user_id
        assert 'email' in response_json['data']


class TestPostMethod:
    """Test cases for POST requests."""

    @pytest.mark.smoke
    @pytest.mark.api
    @pytest.mark.post
    @allure.title("Create new user")
    @allure.description("Test POST method to create a new user")
    def test_post_method(self, playwright: Playwright):
        """
        Test POST request to create a new user.

        Expected:
            - Status code: 201 (Created)
            - Response contains created user data
        """
        api_context = playwright.request.new_context()
        url = config.base_url + '/users'
        api_response = api_context.post(url, data=config.post_data)

        allure.attach(url, name="Request URL", attachment_type="text/plain")
        attach_json_to_allure(config.post_data, "Request Payload")

        assert api_response.status == 201, "Expected status 201 for POST /users"
        response_body = api_response.json()

        attach_json_to_allure(response_body, "Response")

        assert 'data' in response_body
        assert response_body['data']['first_name'] == 'Ashish'
        assert response_body['data']['email'] == 'ashish@xyz.com'


class TestPutMethod:
    """Test cases for PUT requests."""

    @pytest.mark.api
    @pytest.mark.put
    @allure.title("Update user")
    @allure.description("Test PUT method to update user details")
    def test_put_method(self, playwright: Playwright):
        """
        Test PUT request to update user information.

        Expected:
            - Status code: 201
            - Response contains updated user data
        """
        api_context = playwright.request.new_context()
        url = config.base_url + '/users'
        api_response = api_context.post(url, data=config.put_data)

        allure.attach(url, name="Request URL", attachment_type="text/plain")
        attach_json_to_allure(config.put_data, "Request Payload")

        assert api_response.status == 201, "Expected status 201 for PUT request"
        response_body = api_response.json()

        attach_json_to_allure(response_body, "Response")

        assert 'data' in response_body
        assert response_body['data']['first_name'] == 'Ashish_new'
        assert response_body['data']['email'] == 'ashish1@xyz.com'


class TestDeleteMethod:
    """Test cases for DELETE requests."""

    @pytest.mark.api
    @pytest.mark.delete
    @allure.title("Delete user by ID")
    @allure.description("Test DELETE method to delete a user")
    def test_delete_with_id(self, playwright: Playwright):
        """
        Test DELETE request to remove a user.

        Expected:
            - Status code: 204 (No Content)
            - User is deleted from the system
        """
        user_id = 1
        api_context = playwright.request.new_context()
        url = config.base_url + f'/users/{user_id}'
        api_response = api_context.delete(url)

        allure.attach(url, name="Request URL", attachment_type="text/plain")

        assert api_response.status == 204, f"Expected status 204 for DELETE /users/{user_id}"
        response_json = api_response.text()

        attach_json_to_allure(response_json, "Response")
