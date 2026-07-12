"""Integration tests that need the local Supabase stack running (supabase start)."""

import socket
import uuid

import pytest
from fastapi.testclient import TestClient

from app.config import get_settings
from app.main import app


def stack_reachable() -> bool:
    settings = get_settings()
    if not settings.supabase_url:
        return False
    host_port = settings.supabase_url.split("//")[1]
    host, _, port = host_port.partition(":")
    try:
        with socket.create_connection((host, int(port or 80)), timeout=2):
            return True
    except OSError:
        return False


pytestmark = pytest.mark.skipif(
    not stack_reachable(), reason="local supabase stack not running"
)


def test_signup_and_login() -> None:
    email = f"test-{uuid.uuid4().hex[:10]}@example.com"
    creds = {"email": email, "password": "a-strong-password-123"}
    with TestClient(app) as client:
        signup = client.post("/auth/signup", json=creds)
        assert signup.status_code == 201, signup.text
        assert signup.json()["user_id"]

        login = client.post("/auth/login", json=creds)
        assert login.status_code == 200, login.text
        assert login.json()["access_token"]


def test_contribution_crud() -> None:
    number = int(uuid.uuid4().int % 1_000_000)
    payload = {
        "org": "example",
        "repo": "integration-test",
        "kind": "issue",
        "number": number,
        "title": "integration test entry",
        "url": f"https://example.com/{number}",
        "opened_on": "2026-07-13",
    }
    with TestClient(app) as client:
        created = client.post("/contributions", json=payload)
        assert created.status_code == 201, created.text
        cid = created.json()["id"]

        listed = client.get("/contributions", params={"org": "example"})
        assert listed.status_code == 200
        assert any(row["id"] == cid for row in listed.json())

        patched = client.patch(f"/contributions/{cid}", params={"status": "closed"})
        assert patched.status_code == 200
        assert patched.json()["status"] == "closed"
