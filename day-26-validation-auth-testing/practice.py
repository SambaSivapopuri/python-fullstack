"""Day 26 practice. Write the code, then run: python practice.py
Every line should say PASS."""
from functools import wraps
from flask import Flask, abort, request

def clean_name(data):
    """Basic: return the stripped name, or None if it is missing, not text or empty."""
    raise NotImplementedError("write your code here")

def valid_email(email):
    """Intermediate: one @, text before it and a dot in the part after it."""
    raise NotImplementedError("write your code here")

def require_role(role):
    """Advanced: decorator. Abort 403 unless header X-Role equals role."""
    raise NotImplementedError("write your code here")

def _role():
    app = Flask(__name__)
    app.add_url_rule("/a", "a", require_role("admin")(lambda: "ok"))
    c = app.test_client()
    return c.get("/a").status_code == 403 and c.get("/a", headers={"X-Role": "admin"}).text == "ok"


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("clean_name", lambda: clean_name({"name": " A "}) == "A" and clean_name({"name": " "}) is None and clean_name({"name": 3}) is None)
check("valid_email", lambda: valid_email("a@b.com") and not valid_email("ab.com") and not valid_email("@b.com"))
check("require_role", _role)
