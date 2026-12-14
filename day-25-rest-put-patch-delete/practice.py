"""Day 25 practice. Write the code, then run: python practice.py
Every line should say PASS."""
def remove(store, key):
    """Basic: delete key from the dict; return 204 if it existed, else 404."""
    raise NotImplementedError("write your code here")

def patch(item, changes, allowed):
    """Intermediate: return a NEW dict applying only changes whose keys are allowed."""
    raise NotImplementedError("write your code here")

def put(data, required):
    """Advanced: return (200, data) only if data has exactly the required keys, else (400, None)."""
    raise NotImplementedError("write your code here")


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("remove", lambda: remove({1: "a"}, 1) == 204 and remove({}, 1) == 404)
check("patch", lambda: patch({"id": 1, "n": "a"}, {"n": "b", "id": 9}, {"n"}) == {"id": 1, "n": "b"})
check("put", lambda: put({"a": 1, "b": 2}, ["a", "b"])[0] == 200 and put({"a": 1}, ["a", "b"]) == (400, None))
