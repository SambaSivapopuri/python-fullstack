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
