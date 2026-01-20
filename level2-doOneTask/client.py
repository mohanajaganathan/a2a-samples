import requests

url = "http://localhost:8001/a2a/v1/message:send"

payload = {
    "action": "reverse",
    "text": "hello world"
}

response = requests.post(url, json=payload)
print(response.json())
