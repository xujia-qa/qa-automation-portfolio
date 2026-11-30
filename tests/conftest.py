import pytest
import requests

LOGIN_URL = "https://dummyjson.com/auth/login"
PAYLOAD = {"username": "emilys", "password": "emilyspass"}

@pytest.fixture(scope="module")
def get_token():
    """登录一次，把 accessToken 交出去"""
    r = requests.post(LOGIN_URL, json=PAYLOAD, timeout=15)
    assert r.status_code == 200
    body = r.json()
    assert "accessToken" in body
    return body["accessToken"]