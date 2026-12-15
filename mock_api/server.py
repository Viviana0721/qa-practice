# -*- coding: utf-8 -*-
"""本地练习用的 Mock API，仅用于接口测试与自动化练习。

运行：
    python mock_api/server.py
    python mock_api/server.py --port 8080
"""
import argparse
import json
import re
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

TOKEN = "demo-token"
USERS = [
    {"id": 1, "name": "张三", "email": "zhangsan@example.com", "role": "user"},
    {"id": 2, "name": "李四", "email": "lisi@example.com", "role": "admin"},
]
NEXT_ID = 3
LOCK = threading.Lock()


class Handler(BaseHTTPRequestHandler):
    server_version = "QAPracticeMock/1.0"

    def log_message(self, fmt, *args):
        print("[API] " + (fmt % args))

    def _send_json(self, status, payload=None):
        body = b"" if payload is None else json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if body:
            self.wfile.write(body)

    def _read_json(self):
        length = int(self.headers.get("Content-Length", "0") or "0")
        raw = self.rfile.read(length) if length else b"{}"
        try:
            data = json.loads(raw.decode("utf-8") or "{}")
        except json.JSONDecodeError:
            return None
        return data if isinstance(data, dict) else None

    def _is_authorized(self):
        return self.headers.get("Authorization", "") == "Bearer " + TOKEN

    def _require_auth(self):
        if not self._is_authorized():
            self._send_json(401, {"error": "unauthorized", "message": "请先登录并携带 Bearer token"})
            return False
        return True

    def _path_parts(self):
        path = urlparse(self.path).path.rstrip("/") or "/"
        return [p for p in path.split("/") if p]

    def do_GET(self):
        parts = self._path_parts()
        if parts == ["api", "health"]:
            return self._send_json(200, {"status": "ok"})
        if parts[:2] != ["api", "users"]:
            return self._send_json(404, {"error": "not_found"})
        if not self._require_auth():
            return
        if len(parts) == 2:
            query = parse_qs(urlparse(self.path).query)
            role = query.get("role", [None])[0]
            with LOCK:
                items = [dict(u) for u in USERS if role is None or u["role"] == role]
            return self._send_json(200, {"items": items, "total": len(items)})
        if len(parts) == 3 and parts[2].isdigit():
            user_id = int(parts[2])
            with LOCK:
                user = next((dict(u) for u in USERS if u["id"] == user_id), None)
            if user is None:
                return self._send_json(404, {"error": "user_not_found"})
            return self._send_json(200, user)
        return self._send_json(404, {"error": "not_found"})

    def do_POST(self):
        parts = self._path_parts()
        if parts == ["api", "login"]:
            data = self._read_json()
            if data is None:
                return self._send_json(400, {"error": "invalid_json"})
            if data.get("username") == "tester" and data.get("password") == "123456":
                return self._send_json(200, {"token": TOKEN})
            return self._send_json(401, {"error": "invalid_credentials"})
        if parts == ["api", "users"]:
            if not self._require_auth():
                return
            data = self._read_json()
            if data is None:
                return self._send_json(400, {"error": "invalid_json"})
            name = str(data.get("name", "")).strip()
            email = str(data.get("email", "")).strip()
            role = str(data.get("role", "user")).strip() or "user"
            if not name or not email:
                return self._send_json(422, {"error": "validation_error", "message": "name 和 email 必填"})
            if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
                return self._send_json(422, {"error": "validation_error", "message": "email 格式不正确"})
            global NEXT_ID
            with LOCK:
                if any(u["email"].lower() == email.lower() for u in USERS):
                    return self._send_json(409, {"error": "email_exists"})
                user = {"id": NEXT_ID, "name": name, "email": email, "role": role}
                USERS.append(user)
                NEXT_ID += 1
            return self._send_json(201, user)
        return self._send_json(404, {"error": "not_found"})

    def do_PUT(self):
        parts = self._path_parts()
        if len(parts) != 3 or parts[:2] != ["api", "users"] or not parts[2].isdigit():
            return self._send_json(404, {"error": "not_found"})
        if not self._require_auth():
            return
        data = self._read_json()
        if data is None:
            return self._send_json(400, {"error": "invalid_json"})
        user_id = int(parts[2])
        with LOCK:
            user = next((u for u in USERS if u["id"] == user_id), None)
            if user is None:
                return self._send_json(404, {"error": "user_not_found"})
            if "name" in data:
                name = str(data["name"]).strip()
                if not name:
                    return self._send_json(422, {"error": "validation_error", "message": "name 不能为空"})
                user["name"] = name
            if "email" in data:
                email = str(data["email"]).strip()
                if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
                    return self._send_json(422, {"error": "validation_error", "message": "email 格式不正确"})
                if any(u["id"] != user_id and u["email"].lower() == email.lower() for u in USERS):
                    return self._send_json(409, {"error": "email_exists"})
                user["email"] = email
            if "role" in data:
                role = str(data["role"]).strip()
                if role not in {"user", "admin"}:
                    return self._send_json(422, {"error": "validation_error", "message": "role 只能是 user 或 admin"})
                user["role"] = role
            result = dict(user)
        return self._send_json(200, result)

    def do_DELETE(self):
        parts = self._path_parts()
        if len(parts) != 3 or parts[:2] != ["api", "users"] or not parts[2].isdigit():
            return self._send_json(404, {"error": "not_found"})
        if not self._require_auth():
            return
        user_id = int(parts[2])
        with LOCK:
            index = next((i for i, u in enumerate(USERS) if u["id"] == user_id), None)
            if index is None:
                return self._send_json(404, {"error": "user_not_found"})
            del USERS[index]
        self.send_response(204)
        self.send_header("Content-Length", "0")
        self.end_headers()


def main():
    parser = argparse.ArgumentParser(description="QA 练习用本地 Mock API")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    server = ThreadingHTTPServer((args.host, args.port), Handler)
    print(f"Mock API 运行在 http://{args.host}:{args.port}")
    print("健康检查: GET /api/health")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n已停止")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
