-- LEVEL: Advanced. Subqueries, EXISTS, CTE, recursive CTE.
SELECT name FROM employees WHERE salary > (SELECT AVG(salary) FROM employees);
SELECT name FROM departments d WHERE EXISTS (SELECT 1 FROM employees e WHERE e.dept_id = d.id);
-- correlated subquery: highest paid in each department
SELECT name, dept_id, salary FROM employees e
WHERE salary = (SELECT MAX(salary) FROM employees WHERE dept_id = e.dept_id);
WITH totals AS (
    SELECT dept_id, SUM(salary) AS total FROM employees GROUP BY dept_id
)
SELECT d.name, t.total FROM totals t JOIN departments d ON d.id = t.dept_id;
-- the management tree
WITH RECURSIVE tree(id, name, level) AS (
    SELECT id, name, 1 FROM employees WHERE manager_id IS NULL
    UNION ALL
    SELECT e.id, e.name, t.level + 1 FROM employees e JOIN tree t ON e.manager_id = t.id
)
SELECT name, level FROM tree ORDER BY level;
-- TRY IT: find the second highest salary in two different ways.
