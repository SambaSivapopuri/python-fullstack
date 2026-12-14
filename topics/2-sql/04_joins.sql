-- LEVEL: Intermediate. INNER, LEFT, SELF, CROSS joins and set operations.
SELECT e.name, d.name AS department FROM employees e JOIN departments d ON d.id = e.dept_id;
SELECT e.name, d.name FROM employees e LEFT JOIN departments d ON d.id = e.dept_id;
-- departments with no employee
SELECT d.name FROM departments d LEFT JOIN employees e ON e.dept_id = d.id WHERE e.id IS NULL;
-- self join: each employee with their manager
SELECT e.name, m.name AS manager FROM employees e LEFT JOIN employees m ON m.id = e.manager_id;
SELECT d.name, e.name FROM departments d CROSS JOIN employees e LIMIT 4;
SELECT name FROM departments UNION SELECT name FROM employees ORDER BY 1;
SELECT id FROM departments EXCEPT SELECT dept_id FROM employees;
-- TRY IT: show each department with its total salary, including empty ones.
