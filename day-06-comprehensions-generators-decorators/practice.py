"""Day 6 practice. Write the code, then run: python practice.py
Every line should say PASS."""
from functools import wraps

def even_squares(limit):
    """Basic: squares of even numbers below limit, using a comprehension."""
    raise NotImplementedError("write your code here")

def fibonacci():
    """Intermediate: endless generator 0, 1, 1, 2, 3, 5..."""
    raise NotImplementedError("write your code here")

def memoize(func):
    """Advanced: decorator that remembers results, so func runs once per argument."""
    raise NotImplementedError("write your code here")

def _memo_works():
    calls = []
    f = memoize(lambda n: calls.append(n) or n * 2)
    return f(4) == 8 and f(4) == 8 and calls == [4]


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("even_squares", lambda: even_squares(7) == [0, 4, 16, 36])
check("fibonacci", lambda: [x for x, _ in zip(fibonacci(), range(7))] == [0, 1, 1, 2, 3, 5, 8])
check("memoize", _memo_works)
