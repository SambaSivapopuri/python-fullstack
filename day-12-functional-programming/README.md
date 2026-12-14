# Day 12: lambda, map, filter, reduce

## Explanation
A **lambda** is a small function without a name: `lambda x: x * 2`.

| Tool | What it does | Example result |
|---|---|---|
| `map` | changes every item | marks plus 5 bonus |
| `filter` | keeps some items | only passing marks |
| `reduce` | combines all into one value | a total |
| `sorted(key=...)` | sorts by your rule | students by marks |

**Functional style:** functions take input and return new output without changing the original data.

Tip: a comprehension is often easier to read than `map` or `filter`.

## Practice
1. Use `map` to convert a list of prices to include 18% tax.
2. Use `filter` to keep names starting with "A".
3. Use `reduce` to find the largest number.

## Basic to advanced
1. **Learn:** run `python levels.py` and read [levels.py](levels.py).
2. **Practice:** complete [practice.py](practice.py), then run `python practice.py`.

| Level | Function | Task |
|---|---|---|
| Basic | `add_tax` | use map to add 18% tax, rounded to 2 places. |
| Intermediate | `product` | multiply everything with reduce; 1 for an empty list. |
| Advanced | `pipeline` | return a function that applies funcs from left to right. |
