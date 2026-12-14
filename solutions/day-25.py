"""Day 25 answers."""
def remove(store, key):
    """Basic: delete key from the dict; return 204 if it existed, else 404."""
    return 204 if store.pop(key, None) is not None else 404

def patch(item, changes, allowed):
    """Intermediate: return a NEW dict applying only changes whose keys are allowed."""
    return item | {k: v for k, v in changes.items() if k in allowed}

def put(data, required):
    """Advanced: return (200, data) only if data has exactly the required keys, else (400, None)."""
    return (200, data) if set(data) == set(required) else (400, None)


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
