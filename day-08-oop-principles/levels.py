"""Day 8: basic to advanced. Run: python levels.py"""
# Basic: inheritance
class Animal:
    def speak(self):
        return "..."
class Cat(Animal):
    def speak(self):
        return "Meow"
print(Cat().speak())

# Intermediate: super() and polymorphism
class Person:
    def __init__(self, name):
        self.name = name
    def role(self):
        return "person"
class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject
    def role(self):
        return f"teaches {self.subject}"
for p in [Person("A"), Teacher("B", "SQL")]:
    print(p.name, p.role())

# Advanced: abstract class, property, composition
from abc import ABC, abstractmethod
class Notifier(ABC):
    @abstractmethod
    def send(self, text): ...
class Email(Notifier):
    def send(self, text):
        return f"Email: {text}"
class Order:
    def __init__(self, notifier: Notifier):
        self.notifier = notifier      # composition
    def place(self):
        return self.notifier.send("Order placed")
print(Order(Email()).place())
