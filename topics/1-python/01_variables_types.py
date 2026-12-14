"""LEVEL: Beginner. Variables, data types, type conversion."""

# A variable is a name for a value
name = "Asha"
age = 20
height = 5.4
passed = True
nothing = None

for value in (name, age, height, passed, nothing):
    print(repr(value), type(value).__name__)

# Conversion
print(int("10") + 5, float("2.5"), str(99) + "%", bool(""), bool("False"))

# Many assignments at once, and swapping
a, b = 1, 2
a, b = b, a
print(a, b)

# Mutable and immutable: two names can share one list
first = [1, 2]
second = first
second.append(3)
print(first, first is second)        # [1, 2, 3] True

# TRY IT: store your name, city and marks, then print them with their types.
