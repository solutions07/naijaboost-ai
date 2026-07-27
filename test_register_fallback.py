from fastapi.testclient import TestClient
from main import app
import uuid

client = TestClient(app)

email = f"test_{uuid.uuid4().hex[:8]}@example.com"
password = "TestPassword123!"

res = client.post("/api/v1/auth/register", json={"email": email, "password": password})
print("Register Status:", res.status_code)
print("Register JSON:", res.json())

