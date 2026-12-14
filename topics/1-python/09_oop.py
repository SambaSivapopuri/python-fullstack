"""LEVEL: Intermediate to Advanced. Object oriented programming."""
from abc import ABC, abstractmethod
from dataclasses import dataclass, field


class Employee(ABC):
    company = "Acme"                       # class attribute

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary               # goes through the setter

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        if value < 0:
            raise ValueError("salary cannot be negative")
        self._salary = value

    @abstractmethod
    def bonus(self): ...

    def __str__(self):
        return f"{type(self).__name__} {self.name} bonus={self.bonus():.0f}"

    def __lt__(self, other):
        return self.salary < other.salary

    @classmethod
    def from_text(cls, text):              # another way to construct
        name, salary = text.split(",")
        return cls(name, int(salary))

    @staticmethod
    def is_valid_name(name):
        return name.isalpha()


class Developer(Employee):
    def bonus(self):
        return self.salary * 0.2


class Manager(Developer):                  # multilevel inheritance
    def bonus(self):
        return super().bonus() + 5000


for person in sorted([Manager("Ravi", 90000), Developer.from_text("Asha,60000")]):
    print(person)
print(Employee.is_valid_name("Asha"), [c.__name__ for c in Manager.__mro__])


@dataclass(order=True)
class Product:
    price: float
    name: str
    tags: list = field(default_factory=list)


print(sorted([Product(20, "Pen"), Product(5, "Clip")]))

# TRY IT: model a library with Book, Member and Loan classes.
