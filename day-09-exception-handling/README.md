# Day 9: Exception Handling and Debugging

## Explanation
An **exception** is an error that happens while the program runs. Handle it so the program does not crash.

```python
try:
    ...            # risky code
except ValueError:
    ...            # runs if that error happens
else:
    ...            # runs if there was no error
finally:
    ...            # always runs
```

| Exception | Cause |
|---|---|
| `ValueError` | right type, wrong value: `int("abc")` |
| `TypeError` | wrong type: `"a" + 1` |
| `KeyError` | missing dictionary key |
| `IndexError` | list position does not exist |
| `ZeroDivisionError` | dividing by zero |
| `FileNotFoundError` | file is missing |

**Custom exception:** your own error type for your own rules.

## Debugging steps
1. Read the **last line** of the traceback first.
2. Go to the line number it shows.
3. Print values, or set a breakpoint in VS Code (click left of the line number, press F5).

## Common mistake
A bare `except:` hides real bugs. Name the exception you expect.

## Practice
1. Keep asking for a number until the user types a valid one.
2. Create `InvalidAgeError` for ages below 18.
