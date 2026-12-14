"""Day 6: basic to advanced. Run: python levels.py"""
# Basic: comprehension
print([n * 2 for n in range(5)])

# Intermediate: generator and iterator
def evens():
    n = 0
    while True:              # endless, but only produces when asked
        yield n
        n += 2
from itertools import islice
print(list(islice(evens(), 5)))

# Advanced: a decorator that takes an argument
from functools import wraps

def repeat(times):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def hello():
    print("hello")
hello()
