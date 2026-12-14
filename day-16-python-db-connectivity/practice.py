"""Day 16 practice. Write the code, then run: python practice.py
Every line should say PASS."""
import sqlite3

def create_table(db):
    """Basic: create table student(name TEXT, marks INTEGER)."""
    raise NotImplementedError("write your code here")

def add_students(db, students):
    """Intermediate: insert a list of (name, marks) tuples and commit."""
    raise NotImplementedError("write your code here")

def as_dicts(db):
    """Advanced: return all students as dicts, ordered by name."""
    raise NotImplementedError("write your code here")

def setup():
    db = sqlite3.connect(":memory:")
    create_table(db)
    add_students(db, [("Ravi", 60), ("Asha", 90)])
    return db


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("create_table", lambda: create_table(sqlite3.connect(":memory:")) is None)
check("add_students", lambda: setup().execute("SELECT COUNT(*) FROM student").fetchone()[0] == 2)
check("as_dicts", lambda: as_dicts(setup())[0] == {"name": "Asha", "marks": 90})
