-- LEVEL: Intermediate. Functions, aggregates, GROUP BY, HAVING, CASE.
SELECT UPPER(name), LENGTH(name), SUBSTR(name, 1, 3) FROM employees;
SELECT name, strftime('%Y', joined) AS year FROM employees;
SELECT COALESCE(dept_id, 0) AS dept, ROUND(salary / 1000.0, 1) AS thousands FROM employees;
SELECT COUNT(*), SUM(salary), AVG(salary), MIN(salary), MAX(salary) FROM employees;
SELECT dept_id, COUNT(*) AS people, AVG(salary) AS average
FROM employees WHERE dept_id IS NOT NULL
GROUP BY dept_id HAVING COUNT(*) >= 1 ORDER BY average DESC;
SELECT name, CASE
         WHEN salary >= 80000 THEN 'high'
         WHEN salary >= 50000 THEN 'medium'
         ELSE 'low'
       END AS band
FROM employees;
-- TRY IT: count employees joined per year.
