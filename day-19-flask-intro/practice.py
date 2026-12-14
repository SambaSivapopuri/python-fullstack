"""Day 19 practice. Write the code, then run: python practice.py
Every line should say PASS."""
from flask import Flask

def add_home(app):
    """Basic: add route / returning 'Welcome'."""
    raise NotImplementedError("write your code here")

def add_about(app):
    """Intermediate: add route /about returning JSON {"course": "Flask"}."""
    raise NotImplementedError("write your code here")

def create_app(name):
    """Advanced: factory that returns a new app with config APP_NAME and route /name showing it."""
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


check("add_home", lambda: get(add_home, "/").text == "Welcome")
check("add_about", lambda: get(add_about, "/about").get_json() == {"course": "Flask"})
check("create_app", lambda: create_app("Demo").test_client().get("/name").text == "Demo")
