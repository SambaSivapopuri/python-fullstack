# Day 2: Variables, Data Types, Operators, Input and Output

## What you will learn
Storing values, the basic data types, doing calculations and talking to the user.

## Explanation
A **variable** is a labelled box that holds a value.
```python
name = "Asha"      # str   (text)
age = 20           # int   (whole number)
cgpa = 8.4         # float (decimal number)
is_student = True  # bool  (True or False)
```
Python works out the type by itself. Use `type(age)` to check it.

### Operators
| Kind | Symbols | Example |
|---|---|---|
| Arithmetic | `+ - * / // % **` | `7 // 2` is 3, `7 % 2` is 1 |
| Comparison | `== != > < >= <=` | `5 > 3` is True |
| Logical | `and or not` | `age > 18 and is_student` |
| Assignment | `= += -=` | `total += 10` |

### Input and output
`input()` **always returns text**. Convert it before doing maths:
```python
marks = int(input("Marks: "))
print(f"You scored {marks}")
```

## Common mistakes
- Writing `=` (store a value) when you mean `==` (compare).
- Adding text to a number without converting it.

## Practice
1. Find the area and perimeter of a rectangle.
2. Convert Celsius to Fahrenheit: `F = C * 9/5 + 32`.
3. Split a restaurant bill equally among friends.

## Basic to advanced
1. **Learn:** run `python levels.py` and read [levels.py](levels.py).
2. **Practice:** complete [practice.py](practice.py), then run `python practice.py`.

| Level | Function | Task |
|---|---|---|
| Basic | `area` | return the area of a rectangle. |
| Intermediate | `to_hours_minutes` | 130 -> '2h 10m' |
| Advanced | `is_leap` | leap year rule using only and / or / not. |
