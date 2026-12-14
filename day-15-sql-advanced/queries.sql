CREATE TABLE departments (id INTEGER PRIMARY KEY, name TEXT);
CREATE TABLE students (
    id INTEGER PRIMARY KEY, name TEXT, marks INTEGER,
    department_id INTEGER REFERENCES departments(id)
);
INSERT INTO departments VALUES (1, 'CSE'), (2, 'ECE'), (3, 'MECH');
INSERT INTO students (name, marks, department_id) VALUES
    ('Asha', 88, 1), ('Ravi', 67, 1), ('John', 75, 2), ('Meena', 92, 2);

SELECT s.name, d.name AS department
FROM students s INNER JOIN departments d ON s.department_id = d.id;

SELECT d.name, COUNT(s.id) AS total, AVG(s.marks) AS average
FROM departments d LEFT JOIN students s ON s.department_id = d.id
GROUP BY d.id;

SELECT department_id, AVG(marks) AS average FROM students
GROUP BY department_id HAVING AVG(marks) > 80;

SELECT name, marks FROM students
WHERE marks > (SELECT AVG(marks) FROM students);
