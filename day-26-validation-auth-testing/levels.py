"""Day 26: basic to advanced. Run: python levels.py"""
from functools import wraps
from flask import Flask, abort, request
from werkzeug.exceptions import HTTPException
app = Flask(__name__)

# Basic: consistent JSON errors
@app.errorhandler(HTTPException)
def errors(e):
    return {"error": e.description}, e.code

# Intermediate: a decorator that protects routes
def need_key(view):
    @wraps(view)
    def wrapper(*args, **kwargs):
        if request.headers.get("X-API-Key") != "demo":
            abort(401)
        return view(*args, **kwargs)
    return wrapper

@app.get("/secret")
@need_key
def secret():
    return {"secret": 42}

# Advanced: test success and failure automatically
client = app.test_client()
assert client.get("/secret").status_code == 401
assert client.get("/secret", headers={"X-API-Key": "demo"}).json == {"secret": 42}
print("All tests passed")
