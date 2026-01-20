from fastapi import FastAPI
from pydantic import BaseModel
import requests
import uvicorn

app = FastAPI()

class Message(BaseModel):
    content: str

@app.post("/message")
def orchestrate(message: Message):
    topic = message.content

    research = requests.post(
        "http://localhost:8004/message",
        json={"content": topic}
    ).json()["content"]

    analysis = requests.post(
        "http://localhost:8005/message",
        json={"content": research}
    ).json()["content"]

    summary = requests.post(
        "http://localhost:8006/message",
        json={"content": analysis}
    ).json()["content"]

    return {"content": summary}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8007)
