import requests

url = 'http://127.0.0.1:8000/api/health'
resp = requests.get(url,timeout=5)

print("状态码:",resp.status_code)
print("响应:",resp.json())