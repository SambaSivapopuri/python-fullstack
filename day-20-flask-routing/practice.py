"""Day 20 practice. Write the code, then run: python practice.py
Every line should say PASS."""
from flask import Flask, request

def add_square(app):
    """Basic: /square/<n> (integer) returns {"result": n*n}."""
    raise NotImplementedError("write your code here")

def add_sum(app):
    """Intermediate: /sum?a=1&b=2 returns {"sum": 3}; status 400 if a value is missing."""
    raise NotImplementedError("write your code here")

def add_header(app):
    """Advanced: add header X-App: school to every response (use after_request)."""
    raise NotImplementedError("write your code here")

def get(setup, path):
    app = Flask(__name__)
    setup(app)
    return app.test_client().get(path)


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("add_square", lambda: get(add_square, "/square/5").get_json() == {"result": 25})
check("add_sum", lambda: get(add_sum, "/sum?a=1&b=2").get_json() == {"sum": 3} and get(add_sum, "/sum?a=1").status_code == 400)
check("add_header", lambda: get(add_header, "/none").headers.get("X-App") == "school")
