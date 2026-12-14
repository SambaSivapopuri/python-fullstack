# Day 6: Comprehensions, Iterators, Generators and Decorators

## Comprehension: build a collection in one line
```python
squares = [n * n for n in range(6)]
evens   = [n for n in range(10) if n % 2 == 0]
```

## Iterator: gives one item at a time
`iter()` creates one and `next()` takes the next item. A `for` loop does this for you.

## Generator: produces values only when asked
It uses `yield`. The function pauses there and continues from the same place next time.
This saves memory: a million numbers need not all be stored.

## Decorator: add behaviour without editing the function
Like putting a cover on a phone: the phone is unchanged but has an extra feature.
```python
@log_call
def greet(name): ...
```
You will see this in Flask: `@app.route("/")`.

## Practice
1. Make a dictionary comprehension of numbers 1 to 5 and their cubes.
2. Write a generator for even numbers.
3. Write a decorator that reports how long a function takes.

## Basic to advanced
1. **Learn:** run `python levels.py` and read [levels.py](levels.py).
2. **Practice:** complete [practice.py](practice.py), then run `python practice.py`.

| Level | Function | Task |
|---|---|---|
| Basic | `even_squares` | squares of even numbers below limit, using a comprehension. |
| Intermediate | `fibonacci` | endless generator 0, 1, 1, 2, 3, 5... |
| Advanced | `memoize` | decorator that remembers results, so func runs once per argument. |
