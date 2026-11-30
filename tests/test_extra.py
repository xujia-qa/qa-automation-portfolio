import requests

ME_URL = "https://dummyjson.com/auth/me"

def test_second_file(get_token):
    headers = {"Authorization": f"Bearer {get_token}"}
    r = requests.get(ME_URL, headers=headers, timeout=15)
    assert r.status_code == 200