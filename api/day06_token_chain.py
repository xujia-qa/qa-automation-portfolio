import requests
import json

LOGIN_URL = "https://dummyjson.com/auth/login"
ME_URL = "https://dummyjson.com/auth/me"

payload = {"username": "emilys", "password": "emilyspass"}
r1 = requests.post(LOGIN_URL, json=payload, timeout=15)
print("1)登录状态码：", r1.status_code)
d1 = r1.json()
print("1)返回的键：", list(d1.keys()))
#print(json.dumps(d1, indent = 2, ensure_ascii=False))

token = d1["accessToken"]
print("2) token 前 20 位:", token[:20])
print("2) token 长度:", len(token))

r_anno = requests.get(ME_URL, timeout=15)
print("3) 不带Token:", r_anno.status_code, r_anno.json().get("message"))

headers = {"Authorization": f"Bearer {token}"}
r2 = requests.get(ME_URL, headers=headers,timeout=15)
#print("4) headers 实际是:", headers)
print("4) 服务器说:", r2.json().get("message"))
print("4) 带 Token:", r2.status_code)
print("4) 我是:", r2.json()["username"])

assert r2.status_code == 200
assert r2.json()["username"] == "emilys"
print("4) 断言全部通过")

r_bad = requests.get(ME_URL, headers={"Authorization": "Bearer wrong-token"}, timeout=15)
print("5) 错 Token:", r_bad.status_code, r_bad.json().get("message"))

r_bad2 = requests.post(LOGIN_URL, json={"username": "emilys", "password": "wrong"}, timeout=15)
print("5) 错密码:", r_bad2.status_code, r_bad2.json().get("message"))