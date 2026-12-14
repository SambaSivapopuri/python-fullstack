"""Day 13 practice. Write the code, then run: python practice.py
Every line should say PASS."""
import sqlite3

def member_table():
    """Basic: SQL that creates table member with id (primary key) and name."""
    raise NotImplementedError("write your code here")

def loan_table():
    """Intermediate: SQL for table loan(id, member_id referencing member(id))."""
    raise NotImplementedError("write your code here")

def enrollment_table():
    """Advanced: table enrollment(student_id, course_id) where the pair is the primary key."""
    raise NotImplementedError("write your code here")

def run(*statements):
    db = sqlite3.connect(":memory:")
    db.execute("PRAGMA foreign_keys = ON")
    for s in statements:
        db.execute(s)
    return db

def rejects(db, sql):
    try:
        db.execute(sql)
    except sqlite3.IntegrityError:
        return True
    return False


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("member_table", lambda: [c[1] for c in run(member_table()).execute("PRAGMA table_info(member)")] == ["id", "name"])
check("loan_table", lambda: rejects(run(member_table(), loan_table()), "INSERT INTO loan (member_id) VALUES (5)"))
check("enrollment_table", lambda: rejects(run(enrollment_table(), "INSERT INTO enrollment VALUES (1,1)"), "INSERT INTO enrollment VALUES (1,1)"))
