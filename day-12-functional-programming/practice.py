"""Day 12 practice. Write the code, then run: python practice.py
Every line should say PASS."""
from functools import reduce

def add_tax(prices):
    """Basic: use map to add 18% tax, rounded to 2 places."""
    raise NotImplementedError("write your code here")

def product(numbers):
    """Intermediate: multiply everything with reduce; 1 for an empty list."""
    raise NotImplementedError("write your code here")

def pipeline(*funcs):
    """Advanced: return a function that applies funcs from left to right."""
    raise NotImplementedError("write your code here")


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("add_tax", lambda: add_tax([100, 50]) == [118.0, 59.0])
check("product", lambda: product([2, 3, 4]) == 24 and product([]) == 1)
check("pipeline", lambda: pipeline(str.strip, str.upper)("  hi ") == "HI")
