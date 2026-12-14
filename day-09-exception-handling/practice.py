"""Day 9 practice. Write the code, then run: python practice.py
Every line should say PASS."""
class AgeError(Exception):
    pass

def safe_int(text, default=0):
    """Basic: convert to int; return default if it is not a number."""
    raise NotImplementedError("write your code here")

def check_age(age):
    """Intermediate: raise AgeError if age < 18, otherwise return age."""
    raise NotImplementedError("write your code here")

def retry(func, attempts):
    """Advanced: call func until it works; after the last failed attempt, let the error through."""
    raise NotImplementedError("write your code here")

def _age_rejected():
    try:
        check_age(10)
    except AgeError:
        return check_age(20) == 20
    return False

def _retry_works():
    values = iter(["x", "x", "7"])
    return retry(lambda: int(next(values)), 3) == 7


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("safe_int", lambda: safe_int("12") == 12 and safe_int("a", -1) == -1)
check("check_age", _age_rejected)
check("retry", _retry_works)
