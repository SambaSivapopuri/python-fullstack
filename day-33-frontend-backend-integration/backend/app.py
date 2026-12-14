from flask import Flask, request

app = Flask(__name__)
tasks = [{"id": 1, "title": "Connect React to Flask"}]


@app.get("/api/tasks")
def list_tasks():
    return tasks


@app.post("/api/tasks")
def add_task():
    data = request.get_json(silent=True)
    title = str(data.get("title", "")).strip() if isinstance(data, dict) else ""
    if not title:
        return {"error": "title is required"}, 400
    task = {"id": len(tasks) + 1, "title": title}
    tasks.append(task)
    return task, 201


if __name__ == "__main__":
    app.run(debug=True)
