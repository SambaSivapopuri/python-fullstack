"""Day 21 practice. Write the code, then run: python practice.py
Every line should say PASS."""
from flask import Flask, render_template_string

def greeting():
    """Basic: template text that shows  Hello <name>!  for the variable name."""
    raise NotImplementedError("write your code here")

def item_list():
    """Intermediate: template that renders <li>item</li> for every value in items, nothing else."""
    raise NotImplementedError("write your code here")

def result():
    """Advanced: show 'Pass' if marks >= 40 else 'Fail', followed by the name in capitals: 'Pass ASHA'."""
    raise NotImplementedError("write your code here")

def render(template, **values):
    with Flask(__name__).app_context():
        return render_template_string(template, **values)


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("greeting", lambda: render(greeting(), name="Ravi") == "Hello Ravi!")
check("item_list", lambda: render(item_list(), items=["a", "b"]) == "<li>a</li><li>b</li>")
check("result", lambda: render(result(), marks=70, name="asha") == "Pass ASHA")
