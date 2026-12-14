"""Day 15 practice. Write the code, then run: python practice.py
Every line should say PASS."""
import sqlite3

def names_with_dept():
    """Basic: employee name and department name, ordered by employee name."""
    raise NotImplementedError("write your code here")

def dept_totals():
    """Intermediate: department name and total salary (0 if nobody), ordered by department name."""
    raise NotImplementedError("write your code here")

def second_highest():
    """Advanced: the second highest salary (one value)."""
    raise NotImplementedError("write your code here")

def rows(sql):
    db = sqlite3.connect(":memory:")
    db.executescript("""CREATE TABLE dept (id INTEGER PRIMARY KEY, name TEXT);
    CREATE TABLE emp (name TEXT, salary INTEGER, dept_id INTEGER);
    INSERT INTO dept VALUES (1,'IT'), (2,'HR'), (3,'QA');
    INSERT INTO emp VALUES ('A',50,1), ('B',70,1), ('C',40,2);""")
    return db.execute(sql).fetchall()


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("names_with_dept", lambda: rows(names_with_dept()) == [("A", "IT"), ("B", "IT"), ("C", "HR")])
check("dept_totals", lambda: rows(dept_totals()) == [("HR", 40), ("IT", 120), ("QA", 0)])
check("second_highest", lambda: rows(second_highest()) == [(50,)])
