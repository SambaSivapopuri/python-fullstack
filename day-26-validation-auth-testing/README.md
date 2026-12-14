# Day 26: Validation, Error Handling, Authentication, API Testing

## Explanation
- **Validation:** reject bad input early with a clear message.
- **Error handlers:** return JSON errors in one consistent shape.
- **Authentication:** *who are you?*
- **Authorization:** *what may you do?*

This example uses a simple **API key** in a header. Real user logins use hashed passwords and tokens (Day 34).

## Testing without a browser
Flask's `test_client()` sends requests from Python.
```
pip install flask pytest
pytest
```

## Practice
1. Validate that `name` is at most 50 characters.
2. Write a test for a missing name.

## Basic to advanced
1. **Learn:** run `python levels.py` and read [levels.py](levels.py).
2. **Practice:** complete [practice.py](practice.py), then run `python practice.py`.

| Level | Function | Task |
|---|---|---|
| Basic | `clean_name` | return the stripped name, or None if it is missing, not text or empty. |
| Intermediate | `valid_email` | one @, text before it and a dot in the part after it. |
| Advanced | `require_role` | decorator. Abort 403 unless header X-Role equals role. |
