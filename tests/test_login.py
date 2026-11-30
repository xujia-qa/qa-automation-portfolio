import requests

ME_URL = "https://dummyjson.com/auth/me"

def test_login(get_token):
    assert len(get_token) > 100

def test_profile(get_token):
    headers = {"Authorization": f"Bearer {get_token}"}
    r2 = requests.get(ME_URL, headers=headers, timeout=15)
    assert r2.status_code == 200
    assert r2.json()["username"] == "emilys"