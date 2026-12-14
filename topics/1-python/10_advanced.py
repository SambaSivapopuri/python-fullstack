"""LEVEL: Advanced. Iterators, generators, decorators, typing, threads, asyncio."""
import asyncio
import time
from concurrent.futures import ThreadPoolExecutor
from functools import wraps
from itertools import accumulate, groupby
from typing import Iterator


class Countdown:                           # your own iterator
    def __init__(self, n):
        self.n = n

    def __iter__(self):
        while self.n:
            yield self.n
            self.n -= 1


def even_numbers(numbers) -> Iterator[int]:
    yield from (n for n in numbers if n % 2 == 0)


print(list(Countdown(3)), list(even_numbers(range(10))))
print(list(accumulate([1, 2, 3])))
print({k: list(v) for k, v in groupby("aaabcc")})


def timed(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"{func.__name__}: {time.perf_counter() - start:.3f}s")
        return result
    return wrapper


@timed
def with_threads():                        # good for waiting tasks (network, disk)
    def work(i):
        time.sleep(0.2)
        return i * 10

    with ThreadPoolExecutor() as pool:
        return list(pool.map(work, range(5)))


async def fetch(i):
    await asyncio.sleep(0.2)
    return i


async def main():
    return await asyncio.gather(*(fetch(i) for i in range(5)))


print(with_threads())
print(asyncio.run(main()))

# TRY IT: write a decorator that retries a failing function 3 times.
