from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient
import os

app = FastAPI()

@app.get("/")
def read_root():
    response = JSONResponse({"status": "success"})
    response.set_cookie(
        key="session_token",
        value="test_token",
        httponly=True,
        max_age=60 * 60 * 24 * 7,
        samesite="lax",
        secure=os.environ.get("ENVIRONMENT", "production") == "production"
    )
    return response

client = TestClient(app)
res = client.get("/")
print(res.headers.get("set-cookie"))
