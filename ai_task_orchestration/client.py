import requests

response = requests.post(
    "http://localhost:8007/message",
    json={"content": "Explain A2A"}
)

print(response.json())
