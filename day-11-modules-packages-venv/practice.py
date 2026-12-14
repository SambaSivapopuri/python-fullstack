"""Day 11 practice. Write the code, then run: python practice.py
Every line should say PASS."""
import importlib
import math
import sys

def hypotenuse(a, b):
    """Basic: use the math module."""
    raise NotImplementedError("write your code here")

def in_venv():
    """Intermediate: True when running inside a virtual environment."""
    raise NotImplementedError("write your code here")

def call(module_name, function_name, value):
    """Advanced: import a module by name (importlib) and call the named function."""
    raise NotImplementedError("write your code here")


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("hypotenuse", lambda: hypotenuse(3, 4) == 5)
check("in_venv", lambda: in_venv() == (sys.prefix != sys.base_prefix))
check("call", lambda: call("math", "factorial", 5) == 120)
