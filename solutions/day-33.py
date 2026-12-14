"""Day 33 answers."""
from flask import Flask, request

def add_list(app, tasks):
    """Basic: GET /api/tasks returns the list."""
    app.add_url_rule("/api/tasks", "list", lambda: tasks)

def add_count(app, tasks):
    """Intermediate: GET /api/count returns {"total": n, "done": m}."""
    app.add_url_rule("/api/count", "count",
                     lambda: {"total": len(tasks), "done": sum(t["done"] for t in tasks)})

def add_toggle(app, tasks):
    """Advanced: PATCH /api/tasks/<id> flips done and returns the task, or 404."""
    @app.patch("/api/tasks/<int:task_id>")
    def toggle(task_id):
        for task in tasks:
            if task["id"] == task_id:
                task["done"] = not task["done"]
                return task
        return {"error": "not found"}, 404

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
