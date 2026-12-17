from client import APIClient
from exceptions import APIClientException

client = APIClient()

# Checking the error handling by making a request 
# which returns an unsuccessful HTTP state
try:
    response = client.get("/posts/999999")
    print(response.json())

except APIClientException as error:
    print("Error:", error)