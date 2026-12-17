
"""
Validation module.
Contains reusable validation functions for API input data.
"""

from exceptions import ValidationException


# Validate post ID
def validate_post_id(post_id):
    if isinstance(post_id, bool) or not isinstance(post_id, int) or post_id <= 0:
        raise ValidationException("Post ID must be a positive integer.")


# Validate post data
def validate_post_data(post_data):
    if not isinstance(post_data, dict):
        raise ValidationException("Post data must be a dictionary.")

    required_fields = ["title", "body", "userId"]

    for field in required_fields:
        if field not in post_data:
            raise ValidationException(f"Missing required field: {field}")

    if not isinstance(post_data["title"], str) or not post_data["title"].strip():
        raise ValidationException("Title cannot be empty.")

    if not isinstance(post_data["body"], str) or not post_data["body"].strip():
        raise ValidationException("Body cannot be empty.")

    user_id = post_data["userId"]

    if isinstance(user_id, bool) or not isinstance(user_id, int) or user_id <= 0:
        raise ValidationException("User ID must be a positive integer.")
