import requests

url = "http://localhost:8002/a2a/v1/message:send"

payload = {
    "text": "Hello from client agent"
}

response = requests.post(url, json=payload)
print(response.json())
