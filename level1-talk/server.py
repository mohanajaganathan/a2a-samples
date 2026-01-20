from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# ----- A2A-style message -----
class Message(BaseModel):
    text: str

# ----- A2A-style endpoint -----
@app.post("/a2a/v1/message:send")
def handle_message(message: Message):
    return {
        "reply": f"I got your message: {message.text}"
    }

# ----- Run server -----
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)
