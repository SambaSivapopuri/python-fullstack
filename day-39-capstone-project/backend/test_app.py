import os
import uuid

os.environ["DATABASE_URL"] = "sqlite:///:memory:"

from app import app  # noqa: E402

client = app.test_client()


def login():
    user = {"username": f"user-{uuid.uuid4().hex[:8]}", "password": "password123"}
    assert client.post("/api/register", json=user).status_code == 201
    token = client.post("/api/login", json=user).get_json()["token"]
    return {"Authorization": f"Bearer {token}"}


def test_login_required():
    assert client.get("/api/tasks").status_code == 401


def test_task_flow_and_privacy():
    owner, other = login(), login()
    created = client.post("/api/tasks", json={"title": "Study"}, headers=owner)
    assert created.status_code == 201
    url = f"/api/tasks/{created.get_json()['id']}"

    assert client.get("/api/tasks", headers=other).get_json() == []
    assert client.delete(url, headers=other).status_code == 404
    assert client.patch(url, json={"done": True}, headers=owner).get_json()["done"] is True
    assert client.delete(url, headers=owner).status_code == 204
