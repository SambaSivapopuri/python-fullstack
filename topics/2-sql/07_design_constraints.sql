-- LEVEL: Intermediate. Keys, constraints, normalization, many-to-many.
PRAGMA foreign_keys = ON;
-- 1NF: one value per cell. 2NF/3NF: each fact stored once, depending only on the key.
CREATE TABLE students (id INTEGER PRIMARY KEY, email TEXT NOT NULL UNIQUE);
CREATE TABLE subjects (id INTEGER PRIMARY KEY, title TEXT NOT NULL);
CREATE TABLE marks (
    student_id INTEGER REFERENCES students(id) ON DELETE CASCADE,
    subject_id INTEGER REFERENCES subjects(id),
    score      INTEGER NOT NULL CHECK (score BETWEEN 0 AND 100),
    PRIMARY KEY (student_id, subject_id)
);
INSERT INTO students VALUES (1, 'a@example.com');
INSERT INTO subjects VALUES (1, 'SQL');
INSERT INTO marks VALUES (1, 1, 80);
-- "OR IGNORE" skips the row that breaks UNIQUE
INSERT OR IGNORE INTO students VALUES (2, 'a@example.com');
SELECT COUNT(*) AS students FROM students;
DELETE FROM students WHERE id = 1;
SELECT COUNT(*) AS marks_left FROM marks;
-- TRY IT: design tables for orders and products.
