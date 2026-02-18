"""
Base API client for making HTTP requests.
Provides a wrapper around Playwright's API context for cleaner test code.
"""

import json
from typing import Dict, Any, Optional
from playwright.sync_api import APIRequestContext


class APIClient:
    """
    Wrapper around Playwright's API context for making HTTP requests.
    """

    def __init__(self, context: APIRequestContext, base_url: str = ""):
        """
        Initialize API client.

        Args:
            context: Playwright APIRequestContext
            base_url: Base URL for all requests
        """
        self.context = context
        self.base_url = base_url

    def get(self, url: str, **kwargs) -> Any:
        """
        Make a GET request.

        Args:
            url: URL endpoint
            **kwargs: Additional arguments to pass to context.get()

        Returns:
            Response object
        """
        return self.context.get(self._build_url(url), **kwargs)

    def post(self, url: str, data: Optional[Dict] = None, **kwargs) -> Any:
        """
        Make a POST request.

        Args:
            url: URL endpoint
            data: Request payload
            **kwargs: Additional arguments to pass to context.post()

        Returns:
            Response object
        """
        return self.context.post(self._build_url(url), data=data, **kwargs)

    def put(self, url: str, data: Optional[Dict] = None, **kwargs) -> Any:
        """
        Make a PUT request.

        Args:
            url: URL endpoint
            data: Request payload
            **kwargs: Additional arguments to pass to context.put()

        Returns:
            Response object
        """
        return self.context.put(self._build_url(url), data=data, **kwargs)

    def patch(self, url: str, data: Optional[Dict] = None, **kwargs) -> Any:
        """
        Make a PATCH request.

        Args:
            url: URL endpoint
            data: Request payload
            **kwargs: Additional arguments to pass to context.patch()

        Returns:
            Response object
        """
        return self.context.patch(self._build_url(url), data=data, **kwargs)

    def delete(self, url: str, **kwargs) -> Any:
        """
        Make a DELETE request.

        Args:
            url: URL endpoint
            **kwargs: Additional arguments to pass to context.delete()

        Returns:
            Response object
        """
        return self.context.delete(self._build_url(url), **kwargs)

    def _build_url(self, url: str) -> str:
        """
        Build full URL from base URL and endpoint.

        Args:
            url: URL endpoint (or full URL if it starts with http)

        Returns:
            Full URL
        """
        if url.startswith("http"):
            return url
        return f"{self.base_url}{url}"

