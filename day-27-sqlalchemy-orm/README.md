# Day 27: ORM Concepts and SQLAlchemy

## Explanation
An **ORM** (Object Relational Mapper) lets you use Python classes instead of writing SQL.

| Database | ORM |
|---|---|
| table | class (model) |
| row | object |
| column | attribute |

## Run
```
pip install flask flask-sqlalchemy
python app.py
```
The SQLite file is created in the `instance/` folder.

## Practice
1. Add a `Course` model.
2. Add an `age` column. (Delete the old `.db` file so the table is rebuilt. Real projects use migrations.)
