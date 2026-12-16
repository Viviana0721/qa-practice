import requests
BASE_URL = "http://127.0.0.1:8000"

def login():
    resp = requests.post(
        f"{BASE_URL}/api/login",
        json={"username":"tester","password":"123456"},
        timeout=5
    )
    resp.raise_for_status()
    return resp.json()["token"]

def auth_headers(token):
    return{"Authorization":f"Bearer {token}"}

def main():
    token = login()
    headers = auth_headers(token)

    create_resp = requests.post(
        f"{BASE_URL}/api/users",
        json={"name": "自动测试用户", "email": "auto_test@example.com"},
        headers=headers,
        timeout=5,
    )
    print("创建状态码:", create_resp.status_code)
    print("创建响应:", create_resp.json())
    assert create_resp.status_code == 201
    user_id = create_resp.json()["id"]

    get_resp = requests.get(
        f"{BASE_URL}/api/users/{user_id}",
        headers=headers,
        timeout=5,
    )
    print("查询状态码:", get_resp.status_code)
    assert get_resp.status_code == 200
    assert get_resp.json()["email"] == "auto_test@example.com"

    update_resp = requests.put(
        f"{BASE_URL}/api/users/{user_id}",
        json={"name": "更新后的用户"},
        headers=headers,
        timeout=5,
    )
    print("更新状态码:", update_resp.status_code)
    assert update_resp.status_code == 200
    assert update_resp.json()["name"] == "更新后的用户"

    delete_resp = requests.delete(
        f"{BASE_URL}/api/users/{user_id}",
        headers=headers,
        timeout=5,
    )
    print("删除状态码:", delete_resp.status_code)
    assert delete_resp.status_code == 204

    after_resp = requests.get(
        f"{BASE_URL}/api/users/{user_id}",
        headers=headers,
        timeout=5,
    )
    print("删除后查询状态码:", after_resp.status_code)
    assert after_resp.status_code == 404

    print("CRUD 流程全部通过")


if __name__ == "__main__":
    main()