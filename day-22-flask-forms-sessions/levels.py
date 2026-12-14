"""Day 22: basic to advanced. Run: python levels.py"""
from flask import Flask, make_response, request, session
app = Flask(__name__)
app.secret_key = "lesson-only"

# Basic: read a form field
@app.post("/hello")
def hello():
    return "Hello " + request.form["name"]

# Intermediate: session counter
@app.get("/visit")
def visit():
    session["n"] = session.get("n", 0) + 1
    return str(session["n"])

# Advanced: a cookie with safety settings
@app.get("/theme")
def theme():
    response = make_response("saved")
    response.set_cookie("theme", "dark", httponly=True, samesite="Lax", max_age=3600)
    return response

client = app.test_client()
print(client.post("/hello", data={"name": "A"}).text, client.get("/visit").text, client.get("/visit").text)
print(client.get("/theme").headers["Set-Cookie"])
