"""
Pytest configuration and fixtures for API automation tests.
This file contains all shared fixtures and configurations for the test suite.
"""

import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="session")
def playwright():
    """
    Provide Playwright instance for the entire test session.
    """
    pw = sync_playwright().start()
    yield pw
    pw.stop()


@pytest.fixture
def api_client(playwright):
    """
    Provide an API context for making HTTP requests.
    Each test gets a fresh API context.
    """
    context = playwright.request.new_context()
    yield context
    context.dispose()

