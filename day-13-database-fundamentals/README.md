# Day 13: Relational Databases, Tables, Keys, Relationships

## Explanation
A **relational database** stores data in **tables**, like linked spreadsheets.

- **Row (record):** one item, such as one student.
- **Column (field):** one property, such as name.
- **Primary key:** uniquely identifies a row (`id`).
- **Foreign key:** points to a primary key in another table.

### Relationships
| Type | Example |
|---|---|
| One to one | person and passport |
| One to many | one department, many students |
| Many to many | students and courses (needs a linking table) |

### Our design
```
departments            students                 enrollments          courses
-----------            --------                 -----------          -------
id (PK)   <---------   department_id (FK)       student_id (FK) -->  id (PK)
name                   id (PK)      <---------  course_id  (FK)      title
                       name, marks
```

**Why not one big table?** The department name would repeat for every student and be hard to update. Splitting it is called **normalization**.

## Practice
1. Design tables for a library: books, members, loans.
2. Mark every primary and foreign key.
3. Which relationship is there between author and book?

## Run
```
python run_sql.py
```
[schema.sql](schema.sql) builds the design above. Try adding an enrollment for student 99 and read the error.

## Basic to advanced
1. **Learn:** run `python levels.py` and read [levels.py](levels.py).
2. **Practice:** complete [practice.py](practice.py), then run `python practice.py`.

| Level | Function | Task |
|---|---|---|
| Basic | `member_table` | SQL that creates table member with id (primary key) and name. |
| Intermediate | `loan_table` | SQL for table loan(id, member_id referencing member(id)). |
| Advanced | `enrollment_table` | table enrollment(student_id, course_id) where the pair is the primary key. |
