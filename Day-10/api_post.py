
import requests

url = "https://jsonplaceholder.typicode.com/posts"

data = {
    "title": "Python FDE Training",
    "body": "Learning API development",
    "userId": 1
}

response = requests.post(url, json=data, timeout=10)

print("Status Code:", response.status_code)
print("Response:", response.json())