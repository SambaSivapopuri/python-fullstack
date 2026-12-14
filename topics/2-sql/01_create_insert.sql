-- LEVEL: Beginner. Create, insert, update, delete, alter.
CREATE TABLE courses (id INTEGER PRIMARY KEY, title TEXT NOT NULL, fee INTEGER DEFAULT 0);
INSERT INTO courses (title, fee) VALUES ('Python', 5000);
INSERT INTO courses (title, fee) VALUES ('SQL', 3000), ('Flask', 4000);
UPDATE courses SET fee = fee + 500 WHERE title = 'SQL';
DELETE FROM courses WHERE title = 'Flask';
ALTER TABLE courses ADD COLUMN duration INTEGER DEFAULT 30;
SELECT * FROM courses;
DROP TABLE courses;
-- TRY IT: create a "books" table and add five books.
