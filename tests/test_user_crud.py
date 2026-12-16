import uuid

import pytest
import requests


@pytest.fixture
def created_user(base_url, auth_headers):
    """创建一个测试用户，测试结束后自动删除。"""
    payload = {
        "name": "自动测试用户",
        "email": f"auto_{uuid.uuid4().hex[:8]}@example.com",
    }

    resp = requests.post(
        f"{base_url}/api/users",
        json=payload,
        headers=auth_headers,
        timeout=5,
    )
    assert resp.status_code == 201, resp.text
    user = resp.json()

    yield user

    # 清理：用户若已被删除，这里返回 404，不影响测试结果
    requests.delete(
        f"{base_url}/api/users/{user['id']}",
        headers=auth_headers,
        timeout=5,
    )


def test_create_user_fields(created_user):
    assert created_user["id"] > 2
    assert created_user["name"] == "自动测试用户"
    assert created_user["email"].startswith("auto_")
    assert created_user["role"] == "user"


def test_get_created_user(base_url, auth_headers, created_user):
    resp = requests.get(
        f"{base_url}/api/users/{created_user['id']}",
        headers=auth_headers,
        timeout=5,
    )
    assert resp.status_code == 200
    assert resp.json()["email"] == created_user["email"]


def test_update_created_user(base_url, auth_headers, created_user):
    resp = requests.put(
        f"{base_url}/api/users/{created_user['id']}",
        json={"name": "更新后的用户"},
        headers=auth_headers,
        timeout=5,
    )
    assert resp.status_code == 200
    assert resp.json()["name"] == "更新后的用户"


def test_delete_created_user(base_url, auth_headers, created_user):
    resp = requests.delete(
        f"{base_url}/api/users/{created_user['id']}",
        headers=auth_headers,
        timeout=5,
    )
    assert resp.status_code == 204

    resp = requests.get(
        f"{base_url}/api/users/{created_user['id']}",
        headers=auth_headers,
        timeout=5,
    )
    assert resp.status_code == 404


def test_create_user_missing_email(base_url, auth_headers):
    resp = requests.post(
        f"{base_url}/api/users",
        json={"name": "缺少邮箱"},
        headers=auth_headers,
        timeout=5,
    )
    assert resp.status_code == 422
    assert resp.json()["error"] == "validation_error"


def test_create_user_duplicate_email(base_url, auth_headers, created_user):
    resp = requests.post(
        f"{base_url}/api/users",
        json={
            "name": "重复邮箱",
            "email": created_user["email"],
        },
        headers=auth_headers,
        timeout=5,
    )
    assert resp.status_code == 409
    assert resp.json()["error"] == "email_exists"

def test_update_user_empty_name(base_url, auth_headers, created_user):
    resp = requests.put(
        f"{base_url}/api/users/{created_user['id']}",
        json={"name": ""},
        headers=auth_headers,
        timeout=5,
    )
    assert resp.status_code == 422
    assert resp.json()["error"] == "validation_error"