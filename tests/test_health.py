import requests

def test_health(base_url):
    resp = requests.get(f"{base_url}/api/health", timeout=5)
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"