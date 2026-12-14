# Day 7: Classes, Objects, Constructors and Methods

## Explanation
A **class** is a blueprint. An **object** is a thing built from it.
One house plan can build many houses.

| Term | Meaning |
|---|---|
| Attribute | data an object holds |
| Method | a function inside a class |
| `__init__` | the constructor, runs when an object is created |
| `self` | the current object |

- **Instance attribute:** different for each object (`self.name`).
- **Class attribute:** shared by all objects (`college`).

## Common mistakes
- Forgetting `self` as the first parameter of a method.
- Writing `_init_` with single underscores. It needs two on each side.

## Practice
1. Create a `Book` class with title, author and price.
2. Create a `Rectangle` class with `area()` and `perimeter()`.
3. Count how many objects were created, using a class attribute.
