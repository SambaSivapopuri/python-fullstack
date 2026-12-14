"""Day 12 answers."""
from functools import reduce

def add_tax(prices):
    """Basic: use map to add 18% tax, rounded to 2 places."""
    return list(map(lambda p: round(p * 1.18, 2), prices))

def product(numbers):
    """Intermediate: multiply everything with reduce; 1 for an empty list."""
    return reduce(lambda a, b: a * b, numbers, 1)

def pipeline(*funcs):
    """Advanced: return a function that applies funcs from left to right."""
    return lambda x: reduce(lambda value, f: f(value), funcs, x)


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
