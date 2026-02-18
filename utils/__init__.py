"""
Utilities package for API automation framework.
Contains helper functions and base classes for API testing.
"""

from .api_client import APIClient
from .api_helpers import (
    attach_json_to_allure,
    validate_response_status,
    validate_response_json_keys,
    get_nested_value
)

__all__ = [
    "APIClient",
    "attach_json_to_allure",
    "validate_response_status",
    "validate_response_json_keys",
    "get_nested_value",
]

