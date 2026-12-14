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
