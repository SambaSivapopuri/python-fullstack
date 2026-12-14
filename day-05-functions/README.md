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
