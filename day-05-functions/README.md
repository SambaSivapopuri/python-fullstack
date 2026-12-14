# Day 5: Functions, Scope, Recursion and Modules

## Explanation
A **function** is a named recipe: write it once, use it many times.
```python
def add(a, b=0):      # b has a default value
    return a + b      # send the result back
```

| Argument style | Example |
|---|---|
| Positional | `add(2, 3)` |
| Keyword | `add(b=3, a=2)` |
| Any number of values | `def f(*args)` |
| Any number of named values | `def f(**kwargs)` |

**print vs return:** `print` only shows a value. `return` gives it back so your code can use it.

**Scope:** a variable made inside a function exists only inside it.

**Recursion:** a function that calls itself. It must have a **base case** that stops it.

**Modular programming:** keep related functions in one file and `import` them.
Here `main.py` uses `calculator.py`.

## Run
```
python main.py
```

## Practice
1. Write `is_even(n)`.
2. Find the nth Fibonacci number using recursion.
3. Add `divide()` to the calculator and handle division by zero.

## Basic to advanced
1. **Learn:** run `python levels.py` and read [levels.py](levels.py).
2. **Practice:** complete [practice.py](practice.py), then run `python practice.py`.

| Level | Function | Task |
|---|---|---|
| Basic | `average` | average of any number of values; 0 when there are none. |
| Intermediate | `flatten` | use recursion. [1, [2, [3]]] -> [1, 2, 3] |
| Advanced | `make_counter` | return a function that gives 1, 2, 3... on each call (closure with nonlocal). |
