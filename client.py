
"""
HTTP Client module.
Provides reusable methods to communicate with REST APIs
using different HTTP methods.
"""

import requests

from config import BASE_URL, HEADERS
from exceptions import (
    NetworkException,
    RequestTimeoutException,
    APIResponseException,
    InvalidMethodException
)

class APIClient:
    """Handles HTTP communication with the configured REST API."""

    # Initialize API client configuration
    def __init__(self):
        self.base_url = BASE_URL.rstrip("/")
        self.headers = HEADERS.copy()
        self.timeout = 10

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

        try:

            response = requests.request(
                method=method.upper(),
                url=url,
                params=params,
                json=json_data,
                headers=request_headers,
                timeout=self.timeout
            )

            response.raise_for_status()

            return response

        except requests.exceptions.Timeout as error:
            raise RequestTimeoutException(
                "The API request timed out."
            ) from error

        except requests.exceptions.ConnectionError as error:
            raise NetworkException(
                "Unable to connect to the API server."
            ) from error

        except requests.exceptions.HTTPError as error:
            status_code = error.response.status_code

            raise APIResponseException(
                status_code,
                f"API request failed with status code {status_code}."
            ) from error

        except requests.exceptions.RequestException as error:
            raise NetworkException(
                "An unexpected network error occurred."
            ) from error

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
