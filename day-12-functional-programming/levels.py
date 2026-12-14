"""Day 12: basic to advanced. Run: python levels.py"""
from functools import partial, reduce
nums = [1, 2, 3, 4]

# Basic: lambda
add = lambda a, b: a + b
print(add(2, 3))

# Intermediate: map, filter, reduce
print(list(map(str, nums)), list(filter(lambda n: n % 2, nums)), reduce(add, nums))

# Advanced: partial and function composition
power_of_two = partial(pow, 2)
def compose(*funcs):
    return lambda x: reduce(lambda value, f: f(value), funcs, x)
print(power_of_two(10), compose(lambda x: x + 1, lambda x: x * 10)(4))
