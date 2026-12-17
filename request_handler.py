
"""
Request Handler module.
Executes HTTP requests and handles request-related exceptions.
"""

import requests

from exceptions import (
    NetworkException,
    RequestTimeoutException,
    APIResponseException
)


class RequestHandler:
    """Handles HTTP request execution and exception handling."""

    # Initialize timeout configuration
    def __init__(self, timeout=10):
        self.timeout = timeout

    # Execute HTTP request
    def execute(self, method, url, params=None, json_data=None, headers=None):

        try:
            response = requests.request(
                method=method,
                url=url,
                params=params,
                json=json_data,
                headers=headers,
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
