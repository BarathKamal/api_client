
"""
Services module.
Contains business logic for performing CRUD operations on posts.
"""

from client import APIClient
from validators import validate_post_id, validate_post_data
from utils import parse_json_response


class PostService:
    """Provides business operations for managing posts."""

    # Initialize API client
    def __init__(self):
        self.client = APIClient()

    # Fetch all posts
    def get_all_posts(self):
        response = self.client.get("/posts")
        return parse_json_response(response)

    # Fetch a post by ID
    def get_post_by_id(self, post_id):
        validate_post_id(post_id)

        response = self.client.get(f"/posts/{post_id}")
        return parse_json_response(response)

    # Create a new post
    def create_post(self, post_data):
        validate_post_data(post_data)

        response = self.client.post("/posts", json_data=post_data)
        return parse_json_response(response)

    # Update an existing post
    def update_post(self, post_id, post_data):
        validate_post_id(post_id)
        validate_post_data(post_data)

        response = self.client.put(
            f"/posts/{post_id}",
            json_data=post_data
        )

        return parse_json_response(response)

    # Delete a post
    def delete_post(self, post_id):
        validate_post_id(post_id)

        response = self.client.delete(f"/posts/{post_id}")

        return {
            "message": "Post deleted successfully.",
            "status_code": response.status_code
        }
