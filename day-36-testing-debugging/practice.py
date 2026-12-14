"""Day 36 practice. Write the code, then run: python practice.py
Every line should say PASS."""
from unittest.mock import Mock

def average(numbers):
    """Basic: fix for empty lists: return 0."""
    raise NotImplementedError("write your code here")

def last_n(items, n):
    """Intermediate: last n items. Careful: n = 0 must give [] (test the edge case)."""
    raise NotImplementedError("write your code here")

def notify_all(users, mailer):
    """Advanced: call mailer.send(user) for every user; return how many succeeded (errors are skipped)."""
    raise NotImplementedError("write your code here")


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("average", lambda: average([]) == 0 and average([2, 4]) == 3)
check("last_n", lambda: last_n([1, 2, 3], 2) == [2, 3] and last_n([1, 2], 0) == [])
check("notify_all", lambda: notify_all("abc", Mock(**{"send.side_effect": [None, ConnectionError, None]})) == 2)
