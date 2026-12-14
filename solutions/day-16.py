"""Day 16 answers."""
import sqlite3

def create_table(db):
    """Basic: create table student(name TEXT, marks INTEGER)."""
    db.execute("CREATE TABLE student (name TEXT, marks INTEGER)")

def add_students(db, students):
    """Intermediate: insert a list of (name, marks) tuples and commit."""
    with db:
        db.executemany("INSERT INTO student VALUES (?, ?)", students)

def as_dicts(db):
    """Advanced: return all students as dicts, ordered by name."""
    cursor = db.execute("SELECT * FROM student ORDER BY name")
    columns = [c[0] for c in cursor.description]
    return [dict(zip(columns, row)) for row in cursor]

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
