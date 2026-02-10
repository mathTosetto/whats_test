import os
import json
from datetime import datetime
from typing import Any
from fastapi import FastAPI, Request, HTTPException, Query, Response

app = FastAPI()

PORT: int = int(os.environ.get("PORT", 3000))
VERIFY_TOKEN: str = os.environ.get("VERIFY_TOKEN")


@app.get("/")
async def verify_webhook(
    mode: str = Query(None, alias="hub.mode"),
    token: str = Query(None, alias="hub.verify_token"),
    challenge: str = Query(None, alias="hub.challenge"),
):
    if mode == "subscribe" and token == VERIFY_TOKEN:
        print("WEBHOOK VERIFIED")
        return Response(content=challenge, media_type="text/plain")
    else:
        raise HTTPException(status_code=403, detail="Verification failed")


@app.post("/")
async def handle_webhook(request: Request):
    body: dict[str, Any] = await request.json()

    timestamp: str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"\n\nWebhook received {timestamp}\n")

    print(json.dumps(body, indent=2))

    return {"status": "success"}


if __name__ == "__main__":
    import uvicorn

    print(f"\nListening on port {PORT}\n")
    uvicorn.run(app, host="0.0.0.0", port=PORT)
