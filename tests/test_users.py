import requests

def test_get_users_with_token(base_url, auth_headers):
    resp = requests.get(
        f"{base_url}/api/users",
        headers=auth_headers,
        timeout=5,
    )
    assert resp.status_code == 200
    data = resp.json()
    assert data["total"] == 2
    assert isinstance(data["items"], list)


def test_get_users_without_token(base_url):
    resp = requests.get(
        f"{base_url}/api/users",
        timeout=5,
    )
    assert resp.status_code == 401
    assert resp.json()["error"] == "unauthorized"

def test_users_role_filter(base_url, auth_headers):
    resp = requests.get(
        f"{base_url}/api/users",
        params={"role": "admin"},
        headers=auth_headers,
        timeout=5,
    )
    assert resp.status_code == 200
    data = resp.json()
    assert data["total"] == 1
    assert all(user["role"] == "admin" for user in data["items"])