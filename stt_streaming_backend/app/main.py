import uvicorn
from fastapi import FastAPI, WebSocket
from fastapi.responses import HTMLResponse
from app.handlers.websocket_handler import handle_websocket

app = FastAPI(title="Beginner STT Streaming Backend")

@app.get("/")
async def get():
    """
    Serves the simple HTML frontend for testing.
    Normally you would use a template or separate frontend app.
    """
    with open("index.html", "r") as f:
        html_content = f.read()
    return HTMLResponse(content=html_content)

@app.websocket("/ws/stream")
async def websocket_endpoint(websocket: WebSocket):
    """
    Main WebSocket endpoint for real-time audio streaming.
    """
    await handle_websocket(websocket)

if __name__ == "__main__":
    # Run the server on localhost:8000
    uvicorn.run(app, host="0.0.0.0", port=8000)
