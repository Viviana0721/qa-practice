import requests
base_url = "http://127.0.0.1:8000"

def check(name,actual,expected):
    if actual == expected:
        print(f"PASS:{name}")
    else:
        print(f"FAIL:{name},期望={expected},实际={actual}")

#1.错误密码
resp = requests.post(
    f"{base_url}/api/login",
    json={"username":"tester","password":"wrong"},
    timeout=5
)
check("未登录状态码",resp.status_code,401)
check("错误密码 error",resp.json().get("error"),"invalid_credentials")

#2.未携带token访问用户列表
resp = requests.get(f"{base_url}/api/users",timeout=5)
check("未登录状态码",resp.status_code,401)
check("未登录 error",resp.json().get("error"),"unauthorized")

#3.非法 JSON
resp = requests.post(
    f"{base_url}/api/login",
    data="{bad json",
    headers={"Content-Type":"application/json"},
    timeout=5
)
check("非法 JSON 状态码",resp.status_code,400)
check("非法 JSON error",resp.json().get("error"),"invalid_json")