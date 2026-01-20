from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI()

class Message(BaseModel):
    content: str

@app.post("/message")
def research(message: Message):
    topic = message.content
    return {"content": f"Facts about {topic}: A2A enables agent collaboration."}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8004)
