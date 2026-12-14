"""Day 5 practice. Write the code, then run: python practice.py
Every line should say PASS."""
def average(*numbers):
    """Basic: average of any number of values; 0 when there are none."""
    raise NotImplementedError("write your code here")

def flatten(data):
    """Intermediate: use recursion. [1, [2, [3]]] -> [1, 2, 3]"""
    raise NotImplementedError("write your code here")

def make_counter():
    """Advanced: return a function that gives 1, 2, 3... on each call (closure with nonlocal)."""
    raise NotImplementedError("write your code here")

def _two_counters():
    a, b = make_counter(), make_counter()
    return (a(), a(), b()) == (1, 2, 1)


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("average", lambda: average(2, 4, 6) == 4 and average() == 0)
check("flatten", lambda: flatten([1, [2, [3, []]], 4]) == [1, 2, 3, 4])
check("make_counter", _two_counters)
