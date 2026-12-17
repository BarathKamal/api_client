
"""
Utility module.
Contains reusable helper functions for API response processing.
"""

from exceptions import InvalidResponseException


# Parse JSON response
def parse_json_response(response):
    try:
        return response.json()

    except ValueError as error:
        raise InvalidResponseException(
            "API returned an invalid JSON response."
        ) from error
