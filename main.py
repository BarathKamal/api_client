from client import APIClient

# instantiating client api class
client = APIClient()

# getting response for get method
response = client.get("/posts/1")

# displaying the response details
print("Status Code:", response.status_code)
print("Response:", response.json())