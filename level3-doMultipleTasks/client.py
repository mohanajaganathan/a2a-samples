import requests

url = "http://localhost:8003/a2a/v1/message:send"

payload = {
    "action": "uppercase",
    "text": "hello from level three"
}

response = requests.post(url, json=payload)
print(response.json())
