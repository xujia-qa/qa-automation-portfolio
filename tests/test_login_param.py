import pytest
import requests

LOGIN_URL = "https://dummyjson.com/auth/login"

CASES = [
    ("emilys", "emilyspass", 200),
    ("emilys", "wrong", 400),
    ("nosuchuser", "whatever", 400),
    ("", "", 400),
]

@pytest.mark.parametrize("username, password, expected_status", CASES)
def test_login_with_data(username, password, expected_status):
    r = requests.post(LOGIN_URL, json={"username": username, "password": password}, timeout=15)
    assert r.status_code == expected_status
    