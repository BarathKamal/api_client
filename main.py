
"""
Main module.
Provides the command-line interface for the REST API Client.
"""

from services import PostService
from exceptions import APIClientException


class PostCLI:
    """Manages the command-line interface for post operations."""

    # Initialize CLI and service
    def __init__(self):
        self.post_service = PostService()

    # Display application menu
    def display_menu(self):
        print("\n========== REST API CLIENT ==========")
        print("1. Fetch all posts")
        print("2. Fetch post by ID")
        print("3. Create a new post")
        print("4. Update an existing post")
        print("5. Delete a post")
        print("6. Exit")
        print("=====================================")

    # Display operation result
    def display_result(self, result):
        print("\n---------- RESULT ----------")
        print(result)
        print("----------------------------")

    # Read and validate positive integer input
    def get_positive_integer(self, message):
        value = input(message)

        try:
            number = int(value)

            if number <= 0:
                raise ValueError

            return number

        except ValueError:
            raise ValueError("Please enter a valid positive integer.")

    # Collect post details from user
    def get_post_data(self):
        title = input("Enter post title: ").strip()
        body = input("Enter post body: ").strip()

        user_id = self.get_positive_integer("Enter user ID: ")

        return {
            "title": title,
            "body": body,
            "userId": user_id
        }

    # Handle fetching all posts
    def handle_get_all_posts(self):
        result = self.post_service.get_all_posts()
        self.display_result(result)

    # Handle fetching a post by ID
    def handle_get_post_by_id(self):
        post_id = self.get_positive_integer("Enter post ID: ")

        result = self.post_service.get_post_by_id(post_id)
        self.display_result(result)

    # Handle creating a new post
    def handle_create_post(self):
        post_data = self.get_post_data()

        result = self.post_service.create_post(post_data)
        self.display_result(result)

    # Handle updating an existing post
    def handle_update_post(self):
        post_id = self.get_positive_integer("Enter post ID: ")
        post_data = self.get_post_data()

        result = self.post_service.update_post(post_id, post_data)
        self.display_result(result)

    # Handle deleting a post
    def handle_delete_post(self):
        post_id = self.get_positive_integer("Enter post ID: ")

        result = self.post_service.delete_post(post_id)
        self.display_result(result)

    # Route menu selection to corresponding operation
    def handle_menu_choice(self, choice):

        match choice:
            case "1":
                self.handle_get_all_posts()

            case "2":
                self.handle_get_post_by_id()

            case "3":
                self.handle_create_post()

            case "4":
                self.handle_update_post()

            case "5":
                self.handle_delete_post()

            case "6":
                print("\nExiting REST API Client...")
                return False

            case _:
                print("\nInvalid menu choice. Please try again.")

        return True

    # Start application
    def run(self):

        while True:
            self.display_menu()

            choice = input("Enter your choice: ").strip()

            try:
                if not self.handle_menu_choice(choice):
                    break

            except APIClientException as error:
                print(f"\nApplication Error: {error}")

            except ValueError as error:
                print(f"\nInput Error: {error}")

            except Exception as error:
                print(f"\nUnexpected Error: {error}")


# Execute application when run directly
if __name__ == "__main__":
    cli = PostCLI()
    cli.run()
