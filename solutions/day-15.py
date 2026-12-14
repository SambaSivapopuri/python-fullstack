"""Day 15 answers."""
import sqlite3

def names_with_dept():
    """Basic: employee name and department name, ordered by employee name."""
    return "SELECT e.name, d.name FROM emp e JOIN dept d ON d.id = e.dept_id ORDER BY e.name"

def dept_totals():
    """Intermediate: department name and total salary (0 if nobody), ordered by department name."""
    return ("SELECT d.name, COALESCE(SUM(e.salary), 0) FROM dept d LEFT JOIN emp e ON e.dept_id = d.id "
            "GROUP BY d.id ORDER BY d.name")

def second_highest():
    """Advanced: the second highest salary (one value)."""
    return "SELECT MAX(salary) FROM emp WHERE salary < (SELECT MAX(salary) FROM emp)"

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
