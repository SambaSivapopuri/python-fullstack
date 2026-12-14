# Day 23: REST API Fundamentals

## Explanation
An **API** lets programs talk to each other. **REST** is a common style for web APIs.

A **resource** is a thing (students, books). Each has a URL. The **method** says what to do.

| Method | URL | Action |
|---|---|---|
| GET | `/students` | list all |
| GET | `/students/5` | get one |
| POST | `/students` | create |
| PUT | `/students/5` | replace |
| PATCH | `/students/5` | change some fields |
| DELETE | `/students/5` | remove |

Use **nouns** in URLs: `/students`, not `/getStudents`.

### Status codes
`200` OK, `201` Created, `204` No content, `400` Bad request, `401` Not logged in,
`403` Not allowed, `404` Not found, `409` Conflict, `500` Server error

### JSON
```json
{"id": 5, "name": "Asha", "active": true, "skills": ["Python"], "mentor": null}
```
JSON uses double quotes and `true`, `false`, `null`.

## Practice
1. Design the URLs for a library API.
2. Choose a status code for: wrong password, missing book, book added.
3. Run `python json_demo.py`.

## Basic to advanced
1. **Learn:** run `python levels.py` and read [levels.py](levels.py).
2. **Practice:** complete [practice.py](practice.py), then run `python practice.py`.

| Level | Function | Task |
|---|---|---|
| Basic | `to_json` | convert the dict to a JSON string. |
| Intermediate | `status_for` | 404 if not found; else POST 201, DELETE 204, others 200. |
| Advanced | `paginate` | return {"data": [...], "page": page, "pages": total_pages}. |
