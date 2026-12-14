"""Day 20: basic to advanced. Run: python levels.py"""
from flask import Flask, abort, make_response, request
app = Flask(__name__)

# Basic: dynamic route
@app.route("/hi/<name>")
def hi(name):
    return f"Hi {name}"

# Intermediate: query string and errors
@app.route("/double")
def double():
    n = request.args.get("n", type=int)
    if n is None:
        abort(400)
    return {"result": n * 2}

# Advanced: build a response, and run code before every request
@app.before_request
def log():
    print("->", request.method, request.path)

@app.route("/custom")
def custom():
    response = make_response("ok", 202)
    response.headers["X-Course"] = "Full Stack"
    return response

client = app.test_client()
print(client.get("/hi/Asha").text, client.get("/double?n=4").json, client.get("/custom").headers["X-Course"])
