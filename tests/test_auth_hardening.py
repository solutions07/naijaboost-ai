import pytest
from fastapi.testclient import TestClient
from models import Base
from main import app, engine

Base.metadata.create_all(bind=engine)
client = TestClient(app)

def test_reset_password_page_route():
    """Verify that GET /reset-password renders the dedicated reset password HTML page."""
    response = client.get("/reset-password")
    assert response.status_code == 200
    assert "Reset Your Password" in response.text
    assert "newPassword" in response.text
    assert "confirmPassword" in response.text

def test_resend_verification_endpoint():
    """Verify that POST /api/v1/auth/resend-verification accepts requests."""
    response = client.post(
        "/api/v1/auth/resend-verification",
        json={"email": "test_verify@naijaboost.ai"}
    )
    assert response.status_code in [200, 429]
    if response.status_code == 200:
        data = response.json()
        assert data["status"] == "success"

def test_auth_hardening_registration():
    """Verify that registration returns reassuring verification dispatch copy."""
    email = "hardening_test_user@naijaboost.ai"
    password = "SecurePassword123!"
    response = client.post(
        "/api/v1/auth/register",
        json={"email": email, "password": password}
    )
    assert response.status_code in [200, 400]
    if response.status_code == 200:
        data = response.json()
        assert data["status"] == "success"
        assert "verification" in data["message"].lower()
