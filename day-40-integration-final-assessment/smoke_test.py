"""Checks a running Day 39 style API.

Usage: python smoke_test.py http://127.0.0.1:5000
It creates a test account on that server.
"""
import json
import sys
import uuid
from urllib.error import HTTPError
from urllib.request import Request, urlopen

BASE = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else "http://127.0.0.1:5000"


def call(method, path, body=None, token=None):
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    data = json.dumps(body).encode() if body else None
    request = Request(BASE + path, data=data, headers=headers, method=method)
    try:
        with urlopen(request, timeout=10) as response:
            text = response.read()
            return response.status, json.loads(text) if text else None
    except HTTPError as error:
        return error.code, None


def check(label, passed):
    print("PASS" if passed else "FAIL", label)
    if not passed:
        sys.exit(1)


user = {"username": f"smoke-{uuid.uuid4().hex[:8]}", "password": uuid.uuid4().hex}

check("tasks need a login", call("GET", "/api/tasks")[0] == 401)
check("register", call("POST", "/api/register", user)[0] == 201)
status, data = call("POST", "/api/login", user)
check("login", status == 200)
token = data["token"]
status, task = call("POST", "/api/tasks", {"title": "Smoke test"}, token)
check("add task", status == 201)
check("delete task", call("DELETE", f"/api/tasks/{task['id']}", token=token)[0] == 204)
print("All checks passed")
