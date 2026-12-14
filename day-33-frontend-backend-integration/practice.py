"""Day 33 practice. Write the code, then run: python practice.py
Every line should say PASS."""
from flask import Flask, request

def add_list(app, tasks):
    """Basic: GET /api/tasks returns the list."""
    raise NotImplementedError("write your code here")

def add_count(app, tasks):
    """Intermediate: GET /api/count returns {"total": n, "done": m}."""
    raise NotImplementedError("write your code here")

def add_toggle(app, tasks):
    """Advanced: PATCH /api/tasks/<id> flips done and returns the task, or 404."""
    raise NotImplementedError("write your code here")

def client(setup):
    app = Flask(__name__)
    setup(app, [{"id": 1, "done": False}])
    return app.test_client()


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("add_list", lambda: client(add_list).get("/api/tasks").get_json() == [{"id": 1, "done": False}])
check("add_count", lambda: client(add_count).get("/api/count").get_json() == {"total": 1, "done": 0})
check("add_toggle", lambda: client(add_toggle).patch("/api/tasks/1").get_json()["done"] is True and client(add_toggle).patch("/api/tasks/9").status_code == 404)
