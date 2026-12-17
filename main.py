from services import PostService
from exceptions import APIClientException

# Checking all the services
service = PostService()

try:
    # GET all posts
    print(service.get_all_posts()[:2])

    # GET post by ID
    print(service.get_post_by_id(1))

    # POST new post
    post = {
        "title": "Learning Python",
        "body": "Learning REST API development.",
        "userId": 1
    }

    print(service.create_post(post))

    # PUT update post
    print(service.update_post(1, post))

    # DELETE post
    print(service.delete_post(1))

except APIClientException as error:
    print("Error:", error)