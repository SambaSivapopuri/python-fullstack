"""Day 33: basic to advanced. Run: python levels.py"""
from flask import Flask, request
app = Flask(__name__)
tasks = []

# Basic: the endpoint React will GET
@app.get("/api/tasks")
def list_tasks():
    return tasks

# Intermediate: the endpoint React will POST to
@app.post("/api/tasks")
def add():
    tasks.append(request.get_json())
    return tasks[-1], 201

# Advanced: allow one other origin (CORS) when not using a proxy
@app.after_request
def cors(response):
    if request.headers.get("Origin") == "http://localhost:5173":
        response.headers["Access-Control-Allow-Origin"] = "http://localhost:5173"
        response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    return response

client = app.test_client()
client.post("/api/tasks", json={"title": "A"})
print(client.get("/api/tasks", headers={"Origin": "http://localhost:5173"}).headers.get("Access-Control-Allow-Origin"))
