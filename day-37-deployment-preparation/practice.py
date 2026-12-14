"""Day 37 practice. Write the code, then run: python practice.py
Every line should say PASS."""
def get_port(env):
    """Basic: return env PORT as an int, 5000 if missing."""
    raise NotImplementedError("write your code here")

def get_flag(env, name):
    """Intermediate: True for 'true', '1' or 'yes' in any case, otherwise False."""
    raise NotImplementedError("write your code here")

def missing(env, required):
    """Advanced: sorted names that are absent or empty."""
    raise NotImplementedError("write your code here")


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("get_port", lambda: get_port({}) == 5000 and get_port({"PORT": "80"}) == 80)
check("get_flag", lambda: get_flag({"D": "YES"}, "D") and not get_flag({"D": "no"}, "D") and not get_flag({}, "D"))
check("missing", lambda: missing({"A": "1", "B": ""}, ["C", "B", "A"]) == ["B", "C"])
