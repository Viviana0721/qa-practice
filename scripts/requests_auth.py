import requests
base_url = "http://127.0.0.1:8000"

login_resp = requests.post(
    f"{base_url}/api/login",
    json={"username":"tester","password":"123456"},
    timeout=5
)
print("登录状态码:",login_resp.status_code)
print("登录响应:",login_resp.json())


token = login_resp.json()["token"]
headers = {"Authorization": f"Bearer {token}"}

users_resp = requests.get(f"{base_url}/api/users",headers=headers, timeout=5)
print("用户列表状态码:", users_resp.status_code)
print("用户列表响应:",users_resp.json())