"""Day 22 practice. Write the code, then run: python practice.py
Every line should say PASS."""
from flask import Flask, request, session

def validate(form):
    """Basic: form is a dict. Return a list of errors: 'name required', 'age must be 18+'."""
    raise NotImplementedError("write your code here")

def add_register(app):
    """Intermediate: POST /register returns 'ok' if validate passes, else status 400."""
    raise NotImplementedError("write your code here")

def add_cart(app):
    """Advanced: POST /cart with form field item; keep a list in the session and return {"items": [...]}."""
    raise NotImplementedError("write your code here")

def client(setup):
    app = Flask(__name__)
    app.secret_key = "test"
    setup(app)
    return app.test_client()

def _cart():
    c = client(add_cart)
    c.post("/cart", data={"item": "pen"})
    return c.post("/cart", data={"item": "bag"}).get_json() == {"items": ["pen", "bag"]}


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("validate", lambda: validate({"name": "A", "age": "20"}) == [] and len(validate({"age": "x"})) == 2)
check("add_register", lambda: client(add_register).post("/register", data={"name": "A", "age": "19"}).text == "ok" and client(add_register).post("/register", data={}).status_code == 400)
check("add_cart", _cart)
