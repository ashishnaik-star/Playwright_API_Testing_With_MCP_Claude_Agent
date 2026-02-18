"""
Utility module for API request helpers.
Contains reusable functions for making API calls and handling responses.
"""

import json
import allure
from typing import Dict, Any, Optional


def attach_json_to_allure(data: Any, name: str = "Data") -> None:
    """
    Attach JSON data to Allure report.

    Args:
        data: Data to attach (will be converted to JSON)
        name: Name of the attachment in the report
    """
    allure.attach(
        json.dumps(data, indent=4),
        name=name,
        attachment_type=allure.attachment_type.JSON
    )


def validate_response_status(response, expected_status: int) -> None:
    """
    Validate API response status code.

    Args:
        response: Playwright API response object
        expected_status: Expected HTTP status code

    Raises:
        AssertionError: If status code doesn't match
    """
    assert response.status == expected_status, \
        f"Expected status {expected_status}, got {response.status}"


def validate_response_json_keys(response_json: Dict, required_keys: list) -> None:
    """
    Validate that response JSON contains all required keys.

    Args:
        response_json: Parsed JSON response
        required_keys: List of keys that must be present

    Raises:
        AssertionError: If any required key is missing
    """
    for key in required_keys:
        assert key in response_json, \
            f"Required key '{key}' not found in response"


def get_nested_value(data: Dict, path: str, default: Any = None) -> Any:
    """
    Get a value from nested dictionary using dot notation.

    Args:
        data: Dictionary to search
        path: Dot-separated path (e.g., "data.user.name")
        default: Default value if path not found

    Returns:
        Value at the specified path or default
    """
    keys = path.split(".")
    value = data

    for key in keys:
        if isinstance(value, dict):
            value = value.get(key)
            if value is None:
                return default
        else:
            return default

    return value

