"""Day 13 answers."""
import sqlite3

def member_table():
    """Basic: SQL that creates table member with id (primary key) and name."""
    return "CREATE TABLE member (id INTEGER PRIMARY KEY, name TEXT)"

def loan_table():
    """Intermediate: SQL for table loan(id, member_id referencing member(id))."""
    return "CREATE TABLE loan (id INTEGER PRIMARY KEY, member_id INTEGER REFERENCES member(id))"

def enrollment_table():
    """Advanced: table enrollment(student_id, course_id) where the pair is the primary key."""
    return "CREATE TABLE enrollment (student_id INTEGER, course_id INTEGER, PRIMARY KEY (student_id, course_id))"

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
