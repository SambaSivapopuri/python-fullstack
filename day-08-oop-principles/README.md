# Day 8: Inheritance, Polymorphism, Encapsulation, Abstraction

| Principle | Simple meaning | Real-life example |
|---|---|---|
| **Inheritance** | a child class reuses the parent class | a child gets family traits |
| **Polymorphism** | same method name, different behaviour | "speak" differs for dog and cat |
| **Encapsulation** | protect data and control access | ATM: you cannot reach the cash box |
| **Abstraction** | show what it does, hide how | you drive without knowing the engine |

### In Python
- Inheritance: `class SavingsAccount(Account):`
- `super()` calls the parent.
- `_name` means "internal, please do not touch". `__name` makes access from outside harder.
- Abstraction uses `ABC` and `@abstractmethod`.

## Practice
1. Make `Shape` abstract, with `Circle` and `Square` children.
2. Add a `CurrentAccount` that allows an overdraft.
3. Try `Account()` directly and read the error.

## Basic to advanced
1. **Learn:** run `python levels.py` and read [levels.py](levels.py).
2. **Practice:** complete [practice.py](practice.py), then run `python practice.py`.

| Level | Function | Task |
|---|---|---|
| Basic | `area` | area of the square. |
| Intermediate | `area` | area of the circle, using 3.14159. |
| Advanced | `largest` | return the shape with the biggest area (polymorphism). |
