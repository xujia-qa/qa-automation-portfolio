import requests
import pytest

LOGIN_URL = "https://dummyjson.com/auth/login"
ME_URL = "https://dummyjson.com/auth/me"
PAYLOAD = {"username": "emilys", "password": "emilyspass"}

@pytest.fixture(scope="module")
def get_token():
    """登录一次，把 accessToken 交出去"""
    r = requests.post(LOGIN_URL, json=PAYLOAD, timeout=15)
    assert r.status_code == 200
    body = r.json()
    assert "accessToken" in body
    return body["accessToken"]

def test_login(get_token):
    assert len(get_token) > 100

def test_profile(get_token):
    headers = {"Authorization": f"Bearer {get_token}"}
    r2 = requests.get(ME_URL, headers=headers, timeout=15)
    assert r2.status_code == 200
    assert r2.json()["username"] == "emilys"