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


@pytest.fixture
def auth_headers() -> dict[str, str]:
    creds = {
        "email": f"test-{uuid.uuid4().hex[:10]}@example.com",
        "password": "a-strong-password-123",
    }
    with TestClient(app) as client:
        signup = client.post("/auth/signup", json=creds)
        assert signup.status_code == 201, signup.text
        token = signup.json()["access_token"]
        assert token, "local stack should return a session on signup"
    return {"Authorization": f"Bearer {token}"}


def test_login_returns_token() -> None:
    creds = {
        "email": f"test-{uuid.uuid4().hex[:10]}@example.com",
        "password": "a-strong-password-123",
    }
    with TestClient(app) as client:
        signup = client.post("/auth/signup", json=creds)
        assert signup.status_code == 201, signup.text
        login = client.post("/auth/login", json=creds)
        assert login.status_code == 200, login.text
        assert login.json()["access_token"]


def test_requires_auth() -> None:
    with TestClient(app) as client:
        response = client.get("/contributions")
    assert response.status_code == 401


def test_contribution_crud_and_attachment(auth_headers: dict[str, str]) -> None:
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
        created = client.post("/contributions", json=payload, headers=auth_headers)
        assert created.status_code == 201, created.text
        cid = created.json()["id"]

        listed = client.get(
            "/contributions", params={"org": "example"}, headers=auth_headers
        )
        assert listed.status_code == 200
        assert any(row["id"] == cid for row in listed.json())

        fetched = client.get(f"/contributions/{cid}", headers=auth_headers)
        assert fetched.status_code == 200
        assert fetched.json()["id"] == cid

        missing = client.get("/contributions/999999999", headers=auth_headers)
        assert missing.status_code == 404

        patched = client.patch(
            f"/contributions/{cid}", params={"status": "closed"}, headers=auth_headers
        )
        assert patched.status_code == 200
        assert patched.json()["status"] == "closed"

        uploaded = client.post(
            f"/contributions/{cid}/attachment",
            files={"file": ("notes.txt", b"some attachment content", "text/plain")},
            headers=auth_headers,
        )
        assert uploaded.status_code == 200, uploaded.text
        assert uploaded.json()["attachment_path"] == f"{cid}/notes.txt"


def test_rls_isolates_users(auth_headers: dict[str, str]) -> None:
    number = int(uuid.uuid4().int % 1_000_000)
    payload = {
        "org": "example",
        "repo": "rls-test",
        "kind": "issue",
        "number": number,
        "title": "visible only to its owner",
        "url": f"https://example.com/{number}",
    }
    other_creds = {
        "email": f"test-{uuid.uuid4().hex[:10]}@example.com",
        "password": "a-strong-password-123",
    }
    with TestClient(app) as client:
        created = client.post("/contributions", json=payload, headers=auth_headers)
        assert created.status_code == 201, created.text
        cid = created.json()["id"]

        other = client.post("/auth/signup", json=other_creds)
        other_headers = {"Authorization": f"Bearer {other.json()['access_token']}"}
        listed = client.get(
            "/contributions", params={"repo": "rls-test"}, headers=other_headers
        )
        listed_ids = [row["id"] for row in listed.json()]
        assert cid not in listed_ids
