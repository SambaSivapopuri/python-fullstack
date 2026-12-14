"""Day 23 practice. Write the code, then run: python practice.py
Every line should say PASS."""
import json

def to_json(book):
    """Basic: convert the dict to a JSON string."""
    raise NotImplementedError("write your code here")

def status_for(method, found=True):
    """Intermediate: 404 if not found; else POST 201, DELETE 204, others 200."""
    raise NotImplementedError("write your code here")

def paginate(items, page, size):
    """Advanced: return {"data": [...], "page": page, "pages": total_pages}."""
    raise NotImplementedError("write your code here")


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("to_json", lambda: json.loads(to_json({"a": True})) == {"a": True})
check("status_for", lambda: [status_for("GET"), status_for("POST"), status_for("DELETE"), status_for("GET", False)] == [200, 201, 204, 404])
check("paginate", lambda: paginate([1, 2, 3, 4, 5], 2, 2) == {"data": [3, 4], "page": 2, "pages": 3})
