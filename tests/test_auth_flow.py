import pytest
from fastapi.testclient import TestClient
from main import app

def test_auth_flow():
  test_user = {
    "email": "testuser@example.com",
    "password": "strongpassword"
  }

  with TestClient(app) as client:
    # 1. Register a new user
    res = client.post("/api/auth/register", json=test_user)
    assert res.status_code == 200, res.text
    data = res.json()
    assert data["email"] == test_user["email"]

    # 2. Login with the new user
    res = client.post("/api/auth/login", json=test_user)
    assert res.status_code == 200, res.text
    token_data = res.json()
    assert "access_token" in token_data

    headers = {
      "Authorization": f"Bearer {token_data['access_token']}"
    }

    # 3. Get current user
    res = client.get("/api/users/me", headers=headers)
    assert res.status_code == 200, res.text
    user_data = res.json()
    assert user_data["email"] == test_user["email"]
