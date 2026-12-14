-- LEVEL: Advanced. Views, indexes, transactions, triggers, upsert.
CREATE VIEW it_staff AS SELECT name, salary FROM employees WHERE dept_id = 1;
SELECT * FROM it_staff;
CREATE INDEX idx_emp_dept ON employees(dept_id);
EXPLAIN QUERY PLAN SELECT * FROM employees WHERE dept_id = 1;
BEGIN;
UPDATE employees SET salary = salary * 2;
ROLLBACK;
SELECT SUM(salary) AS unchanged FROM employees;
CREATE TABLE salary_log (emp_id INTEGER, old INTEGER, new INTEGER);
CREATE TRIGGER log_salary AFTER UPDATE OF salary ON employees
BEGIN
    INSERT INTO salary_log VALUES (OLD.id, OLD.salary, NEW.salary);
END;
UPDATE employees SET salary = 70000 WHERE id = 2;
SELECT * FROM salary_log;
INSERT INTO departments (id, name) VALUES (1, 'Tech')
ON CONFLICT(id) DO UPDATE SET name = excluded.name;
SELECT * FROM departments;
-- TRY IT: create a view showing each employee with department and manager.
