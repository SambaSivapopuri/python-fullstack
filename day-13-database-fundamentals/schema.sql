PRAGMA foreign_keys = ON;

CREATE TABLE departments (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE students (
    id INTEGER PRIMARY KEY, name TEXT NOT NULL, marks INTEGER,
    department_id INTEGER NOT NULL REFERENCES departments(id)
);
CREATE TABLE courses (id INTEGER PRIMARY KEY, title TEXT NOT NULL);
CREATE TABLE enrollments (
    student_id INTEGER REFERENCES students(id),
    course_id  INTEGER REFERENCES courses(id),
    PRIMARY KEY (student_id, course_id)
);

INSERT INTO departments VALUES (1, 'CSE');
INSERT INTO students VALUES (1, 'Asha', 88, 1), (2, 'Ravi', 67, 1);
INSERT INTO courses VALUES (1, 'Python'), (2, 'SQL');
INSERT INTO enrollments VALUES (1, 1), (1, 2), (2, 1);

SELECT * FROM students;
SELECT * FROM enrollments;
