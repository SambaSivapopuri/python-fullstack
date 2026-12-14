# Day 15: Joins, Subqueries, Grouping and Aggregates

## Joins combine tables
| Join | Returns |
|---|---|
| `INNER JOIN` | only rows that match in both tables |
| `LEFT JOIN` | all left rows, with `NULL` where there is no match |

## Aggregates
`COUNT`, `SUM`, `AVG`, `MIN`, `MAX` turn many rows into one value.
- `GROUP BY` makes one result per group.
- `WHERE` filters rows **before** grouping. `HAVING` filters groups **after**.

## Subquery
A query inside a query, for example students above the average.

## Run
```
python run_sql.py
```

## Practice
1. Count students in each department, including empty departments.
2. Find the topper of each department.
3. Find the second highest marks.

## Basic to advanced
1. **Learn:** run `python levels.py` and read [levels.py](levels.py).
2. **Practice:** complete [practice.py](practice.py), then run `python practice.py`.

| Level | Function | Task |
|---|---|---|
| Basic | `names_with_dept` | employee name and department name, ordered by employee name. |
| Intermediate | `dept_totals` | department name and total salary (0 if nobody), ordered by department name. |
| Advanced | `second_highest` | the second highest salary (one value). |
