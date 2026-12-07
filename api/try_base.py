from base_api import BaseApi

api = BaseApi()

r1 = api.post("/login", json={"username": "xujia", "password": "123456"})
print("登录:", r1.status_code, r1.json())

token = r1.json()["data"]["token"]

r2 = api.get("/profile", headers={"Authorization": f"Bearer {token}"})
print("资料:", r2.status_code, r2.json())