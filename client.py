
"""
HTTP Client module.
Prepares API requests and provides interfaces
for different HTTP operations.
"""

from config import BASE_URL, HEADERS
from request_handler import RequestHandler
from exceptions import InvalidMethodException


class APIClient:
    """Provides an interface for communicating with REST APIs."""

    # Initialize API client
    def __init__(self):
        self.base_url = BASE_URL.rstrip("/")
        self.headers = HEADERS.copy()
        self.request_handler = RequestHandler(timeout=10)

    # Handle generic HTTP requests
    def request(self, method, endpoint, params=None, json_data=None, headers=None):

        allowed_methods = ["GET", "POST", "PUT", "DELETE"]

        method = method.upper()

        if method not in allowed_methods:
            raise InvalidMethodException(
                f"Unsupported HTTP method: {method}"
            )

        url = f"{self.base_url}/{endpoint.lstrip('/')}"

        request_headers = self.headers.copy()

        if headers:
            request_headers.update(headers)

        return self.request_handler.execute(
            method=method,
            url=url,
            params=params,
            json_data=json_data,
            headers=request_headers
        )

    # Send GET request
    def get(self, endpoint, params=None, headers=None):
        return self.request(
            "GET", endpoint, params=params, headers=headers
        )

    # Send POST request
    def post(self, endpoint, json_data=None, headers=None):
        return self.request(
            "POST", endpoint, json_data=json_data, headers=headers
        )

    # Send PUT request
    def put(self, endpoint, json_data=None, headers=None):
        return self.request(
            "PUT", endpoint, json_data=json_data, headers=headers
        )

    # Send DELETE request
    def delete(self, endpoint, headers=None):
        return self.request(
            "DELETE", endpoint, headers=headers
        )
