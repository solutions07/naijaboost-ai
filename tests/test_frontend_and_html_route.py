"""Tests for Phase 4 Frontend Conversational UI and HTML template rendering."""
from __future__ import annotations

from pathlib import Path
import pytest
from fastapi.testclient import TestClient

from main import app


@pytest.fixture
def test_client() -> TestClient:
    return TestClient(app)


def test_frontend_template_file_exists() -> None:
    """Verify that templates/landing.html and templates/index.html exist and contain required tokens."""
    landing_file = Path("templates/landing.html")
    assert landing_file.exists(), "templates/landing.html does not exist"

    content = landing_file.read_text(encoding="utf-8")
    assert "var(--accent-orange)" in content, "Disruptive Orange accent missing"
    assert "var(--bg-dark)" in content, "Deep Charcoal background missing"
    assert "NaijaBoost AI" in content and "Work Smartly. Spend Wisely." in content, "Required brand slogan missing"
    assert "One Platform. Every Campaign. Powered by AI." in content, "Top trust badge missing"
    assert "aiChatWindow" in content, "AI Consultant Chat window missing"
    assert "authCard" in content, "Auth card missing"

def test_fastapi_html_route_root(test_client: TestClient) -> None:
    """Verify GET / returns 200 OK and renders Public Landing Page."""
    response = test_client.get("/")
    assert response.status_code == 200, response.text
    assert "text/html" in response.headers.get("content-type", "").lower()
    assert "NaijaBoost AI" in response.text
    assert "Work Smartly. Spend Wisely." in response.text
    assert "One Platform. Every Campaign. Powered by AI." in response.text


def test_fastapi_status_endpoint(test_client: TestClient) -> None:
    """Verify GET /api/v1/status returns API status cleanly."""
    response = test_client.get("/api/v1/status")
    assert response.status_code == 200
    assert response.json()["Status"] == "NaijaBoost AI Backend is Online"

def test_authenticated_dashboard_template() -> None:
    """Verify templates/index.html contains Phase 7.1 Authenticated Dashboard tokens."""
    index_file = Path("templates/index.html")
    assert index_file.exists(), "templates/index.html does not exist"
    content = index_file.read_text(encoding="utf-8")
    assert "appSidebar" in content, "Sidebar navigation missing"
    assert "userGreeting" in content, "Dynamic user greeting missing"
    assert "quick-actions-grid" in content, "Quick actions grid missing"
    assert "activeCampaignsSection" in content, "Active campaigns section missing"

