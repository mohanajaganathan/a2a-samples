from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI()

class Message(BaseModel):
    content: str

@app.post("/message")
def summarize(message: Message):
    return {"content": f"Final answer: {message.content}"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8006)
