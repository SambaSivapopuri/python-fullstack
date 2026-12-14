-- LEVEL: Advanced. Window functions keep every row while calculating across rows.
SELECT name, salary,
       ROW_NUMBER() OVER (ORDER BY salary DESC) AS row_no,
       RANK()       OVER (ORDER BY salary DESC) AS rank_no
FROM employees;
SELECT name, dept_id, salary,
       AVG(salary) OVER (PARTITION BY dept_id) AS dept_average
FROM employees;
SELECT name, joined, SUM(salary) OVER (ORDER BY joined) AS running_total FROM employees;
SELECT name, salary, salary - LAG(salary) OVER (ORDER BY salary) AS gap FROM employees;
-- TRY IT: show the top 2 earners of each department.
