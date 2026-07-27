from fastapi.testclient import TestClient
from main import app, get_current_user
import uuid

# Mock the current user dependency
async def override_get_current_user():
    return {"user_id": "NB-123456"}
app.dependency_overrides[get_current_user] = override_get_current_user

client = TestClient(app)

# Trigger the new endpoint
res = client.get("/api/v1/wallet/transactions")
print("Status:", res.status_code)
print("Data:", res.json())
