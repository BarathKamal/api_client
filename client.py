
"""
HTTP Client module.
Provides reusable methods to communicate with REST APIs
using different HTTP methods.
"""

import requests

from config import BASE_URL, HEADERS


class APIClient:
    """Handles HTTP communication with the configured REST API."""

    # Initialize API client configuration
    def __init__(self):
        self.base_url = BASE_URL.rstrip("/")
        self.headers = HEADERS.copy()
        self.timeout = 10

    # Handle generic HTTP requests
    def request(self, method, endpoint, params=None, json_data=None, headers=None):

        url = f"{self.base_url}/{endpoint.lstrip('/')}"

        request_headers = self.headers.copy()

        if headers:
            request_headers.update(headers)

        response = requests.request(
            method=method.upper(),
            url=url,
            params=params,
            json=json_data,
            headers=request_headers,
            timeout=self.timeout
        )

        return response

    # Send GET request
    def get(self, endpoint, params=None, headers=None):
        return self.request("GET", endpoint, params=params, headers=headers)

    # Send POST request
    def post(self, endpoint, json_data=None, headers=None):
        return self.request("POST", endpoint, json_data=json_data, headers=headers)

    # Send PUT request
    def put(self, endpoint, json_data=None, headers=None):
        return self.request("PUT", endpoint, json_data=json_data, headers=headers)

    # Send DELETE request
    def delete(self, endpoint, headers=None):
        return self.request("DELETE", endpoint, headers=headers)
