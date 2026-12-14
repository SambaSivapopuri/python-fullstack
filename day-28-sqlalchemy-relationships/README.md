# Day 28: Relationships and CRUD with SQLAlchemy

## Explanation
One **department** has many **students**.
- `ForeignKey` stores the link in the table.
- `relationship` lets you write `department.students` and `student.department`.

| CRUD | Code |
|---|---|
| Create | `db.session.add(obj)` |
| Read | `db.session.get(Model, id)` or `db.select(Model)` |
| Update | change an attribute |
| Delete | `db.session.delete(obj)` |

Nothing is saved until `db.session.commit()`.

## Run
```
pip install flask flask-sqlalchemy
python app.py
```

## Practice
1. Turn these operations into REST routes.
2. Design a many-to-many link between students and courses.

## Basic to advanced
1. **Learn:** run `python levels.py` and read [levels.py](levels.py).
2. **Practice:** complete [practice.py](practice.py), then run `python practice.py`.

| Level | Function | Task |
|---|---|---|
| Basic | `create_author` | save an author together with their books. |
| Intermediate | `author_of` | return the author's name for a book title. |
| Advanced | `delete_author` | delete the author (the books go too) and return how many books remain. |
