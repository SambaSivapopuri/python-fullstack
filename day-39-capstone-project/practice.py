"""Day 39 practice. Write the code, then run: python practice.py
Every line should say PASS."""
def search(tasks, word):
    """Basic: tasks whose title contains word, ignoring case. (New feature: search)"""
    raise NotImplementedError("write your code here")

def by_priority(tasks):
    """Intermediate: unfinished first, then priority 1, 2, 3."""
    raise NotImplementedError("write your code here")

def overdue(tasks, today):
    """Advanced: titles of unfinished tasks whose due date 'YYYY-MM-DD' is before today."""
    raise NotImplementedError("write your code here")

DATA = [{"title": "Read SQL", "done": True, "priority": 1, "due": "2027-01-01"},
        {"title": "Build API", "done": False, "priority": 2, "due": "2027-01-02"},
        {"title": "Test sql", "done": False, "priority": 1, "due": "2027-03-01"}]


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("search", lambda: [t["title"] for t in search(DATA, "SQL")] == ["Read SQL", "Test sql"])
check("by_priority", lambda: [t["title"] for t in by_priority(DATA)] == ["Test sql", "Build API", "Read SQL"])
check("overdue", lambda: overdue(DATA, "2027-02-01") == ["Build API"])
