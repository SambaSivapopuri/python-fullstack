# Day 3: Conditions, Loops and Patterns

## Explanation
**Conditions** let a program decide. **Loops** let it repeat.

```python
if marks >= 90:
    grade = "A"
elif marks >= 75:
    grade = "B"
else:
    grade = "C"
```
Indentation (4 spaces) tells Python which lines belong to the block.

| Loop | Use it when |
|---|---|
| `for` | you know what you are looping over |
| `while` | you repeat until a condition becomes false |

- `range(1, 6)` gives 1, 2, 3, 4, 5 (the end value is not included).
- `break` leaves the loop. `continue` skips to the next turn.

### How to solve pattern problems
1. The outer loop is for **rows**.
2. Work out what each row contains in terms of the row number.
```
*        row 1: 1 star
**       row 2: 2 stars
***      row 3: 3 stars
```

## Common mistakes
- Forgetting the colon `:`.
- A `while` loop whose condition never changes, so it never stops.

## Practice
1. Print the multiplication table of any number.
2. Check whether a number is prime.
3. Print an inverted triangle and a number triangle.

## Basic to advanced
1. **Learn:** run `python levels.py` and read [levels.py](levels.py).
2. **Practice:** complete [practice.py](practice.py), then run `python practice.py`.

| Level | Function | Task |
|---|---|---|
| Basic | `grade` | 90+ 'A', 75+ 'B', 40+ 'C', otherwise 'F'. |
| Intermediate | `pyramid` | return a list of lines of a star pyramid, e.g. 2 -> [' *', '***'] |
| Advanced | `primes_up_to` | return all prime numbers up to and including limit. |
