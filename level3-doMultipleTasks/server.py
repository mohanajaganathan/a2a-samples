from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Request(BaseModel):
    action: str
    text: str

@app.post("/a2a/v1/message:send")
def handle_message(req: Request):
    if req.action == "reverse":
        result = req.text[::-1]
    elif req.action == "count":
        result = len(req.text.split())
    elif req.action == "uppercase":
        result = req.text.upper()
    elif req.action == "lowercase":
        result = req.text.lower()
    else:
        result = "Unsupported action"

    return {
        "action": req.action,
        "result": result
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8003)
