"""LEVEL: Intermediate. Functions, scope, recursion, lambda."""
from functools import lru_cache, partial, reduce


def add(a: int, b: int = 10) -> int:
    """Return the sum of a and b."""
    return a + b


print(add(1), add(1, 2), add(b=5, a=5), add.__doc__)


def show(first, *args, sep="-", **kwargs):
    print(first, args, sep, kwargs)


show(1, 2, 3, sep=":", x=1)
show(*[1, 2], **{"y": 2})


def stats(values):
    return min(values), max(values)      # returns a tuple


low, high = stats([3, 1, 9])
print(low, high)

total = 0


def bump():
    global total                          # use sparingly
    total += 1


bump()
print(total)


@lru_cache
def fib(n):                               # recursion + memory
    return n if n < 2 else fib(n - 1) + fib(n - 2)


print(fib(50))
people = [("Ravi", 25), ("Asha", 20)]
print(sorted(people, key=lambda p: p[1]))
print(list(map(abs, [-1, 2])), list(filter(None, [0, 1, "", "x"])))
print(reduce(lambda x, y: x * y, [1, 2, 3, 4]), partial(int, base=2)("101"))


# Common trap: never use a list as a default value
def collect(item, box=None):
    box = [] if box is None else box
    box.append(item)
    return box


print(collect(1), collect(2))

# TRY IT: write a recursive binary search.
