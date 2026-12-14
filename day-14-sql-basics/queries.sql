CREATE TABLE students (
    id     INTEGER PRIMARY KEY,
    name   TEXT    NOT NULL,
    email  TEXT    UNIQUE,
    marks  INTEGER CHECK (marks BETWEEN 0 AND 100),
    city   TEXT    DEFAULT 'Chennai'
);

INSERT INTO students (name, email, marks) VALUES
    ('Asha', 'asha@example.com', 88),
    ('Ravi', 'ravi@example.com', 67),
    ('John', 'john@example.com', 45);

UPDATE students SET marks = 72 WHERE name = 'Ravi';
DELETE FROM students WHERE name = 'John';

SELECT * FROM students;
SELECT name, marks FROM students WHERE marks > 70 ORDER BY marks DESC;
