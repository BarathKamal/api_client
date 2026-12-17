"""
Custom exception module.
Defines application-specific exceptions for API communication,
HTTP errors, network failures, and invalid responses.
"""


# Base exception for API client errors
class APIClientException(Exception):
    """Base exception for all API client-related errors."""


# Handle network connection failures
class NetworkException(APIClientException):
    """Raised when a network connection fails."""


# Handle connection timeouts
class RequestTimeoutException(APIClientException):
    """Raised when an API request exceeds the configured timeout."""


# Handle HTTP response errors
class APIResponseException(APIClientException):
    """Raised when the API returns an unsuccessful HTTP status code."""

    # Initialize HTTP error details
    def __init__(self, status_code, message):
        self.status_code = status_code
        self.message = message
        super().__init__(message)


# Handle invalid JSON or unexpected responses
class InvalidResponseException(APIClientException):
    """Raised when the API returns an unexpected or invalid response."""


# Handle invalid HTTP methods
class InvalidMethodException(APIClientException):
    """Raised when an unsupported HTTP method is used."""


# Handle invalid user input
class ValidationException(APIClientException):
    """Raised when user-provided data fails validation."""
