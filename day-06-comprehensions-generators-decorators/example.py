from functools import wraps

print([n * n for n in range(6)])
print({word: len(word) for word in ["flask", "react"]})

items = iter([10, 20])
print(next(items), next(items))


def countdown(n):
    while n > 0:
        yield n
        n -= 1


for value in countdown(3):
    print(value)


def log_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        result = func(*args, **kwargs)
        print("Done")
        return result
    return wrapper


@log_call
def greet(name):
    print(f"Hello, {name}")


greet("Students")
