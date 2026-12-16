import pytest
import requests


@pytest.mark.parametrize(
    "username,password,expected_status,expected_error",
    [
        ("tester", "123456", 200, None),
        ("tester", "wrong", 401, "invalid_credentials"),
        ("john", "true", 401, "invalid_credentials"),
    ],
    ids=["correct", "wrong_password", "unknown_user"],
)
def test_login(base_url, username, password, expected_status, expected_error):
    resp = requests.post(
        f"{base_url}/api/login",
        json={"username": username, "password": password},
        timeout=5,
    )

    assert resp.status_code == expected_status

    if expected_error is not None:
        assert resp.json()["error"] == expected_error
    else:
        assert resp.json()["token"] == "demo-token"

def test_login_invalid_json(base_url):
    resp = requests.post(
        f"{base_url}/api/login",
        data="{bad json",
        headers={"Content-Type": "application/json"},
        timeout=5,
    )
    assert resp.status_code == 400
    assert resp.json()["error"] == "invalid_json"