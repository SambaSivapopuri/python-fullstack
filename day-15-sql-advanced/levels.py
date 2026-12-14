"""Day 15: basic to advanced. Run: python levels.py"""
import sqlite3
db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE dept (id INTEGER PRIMARY KEY, name TEXT);
CREATE TABLE emp (name TEXT, salary INTEGER, dept_id INTEGER);
INSERT INTO dept VALUES (1,'IT'), (2,'HR');
INSERT INTO emp VALUES ('A',50,1), ('B',70,1), ('C',40,2);
""")
def show(sql):
    print(db.execute(sql).fetchall())

# Basic: join
show("SELECT e.name, d.name FROM emp e JOIN dept d ON d.id = e.dept_id")
# Intermediate: group and having
show("SELECT dept_id, COUNT(*), SUM(salary) FROM emp GROUP BY dept_id HAVING COUNT(*) > 1")
# Advanced: common table expression and window function
show("""WITH ranked AS (
  SELECT name, dept_id, RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS r FROM emp)
SELECT name, dept_id FROM ranked WHERE r = 1""")
