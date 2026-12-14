-- LEVEL: Beginner. SELECT, WHERE, ORDER BY, LIMIT, NULL.
SELECT name, salary FROM employees;
SELECT name AS employee, salary * 12 AS yearly FROM employees;
SELECT name FROM employees WHERE salary >= 60000 AND dept_id = 1;
SELECT name FROM employees WHERE salary BETWEEN 40000 AND 60000;
SELECT name FROM employees WHERE dept_id IN (2, 3);
SELECT name FROM employees WHERE name LIKE '%a';
SELECT name FROM employees WHERE dept_id IS NULL;
SELECT DISTINCT dept_id FROM employees;
SELECT name, salary FROM employees ORDER BY salary DESC LIMIT 2 OFFSET 1;
-- TRY IT: list employees who joined after 2022, newest first.
