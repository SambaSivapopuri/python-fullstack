-- Sample data used by every lesson. run_sql.py loads it first.
CREATE TABLE departments (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
CREATE TABLE employees (
    id         INTEGER PRIMARY KEY,
    name       TEXT    NOT NULL,
    salary     INTEGER NOT NULL CHECK (salary > 0),
    joined     TEXT    NOT NULL,
    dept_id    INTEGER REFERENCES departments(id),
    manager_id INTEGER REFERENCES employees(id)
);
INSERT INTO departments VALUES (1, 'IT'), (2, 'HR'), (3, 'Sales');
INSERT INTO employees VALUES
    (1, 'Meena', 90000, '2020-01-15', 1, NULL),
    (2, 'Ravi',  60000, '2021-03-10', 1, 1),
    (3, 'Asha',  65000, '2022-07-01', 1, 1),
    (4, 'John',  40000, '2023-02-20', 2, 1),
    (5, 'Sara',  45000, '2024-05-05', NULL, 4);
