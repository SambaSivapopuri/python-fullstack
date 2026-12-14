class Student:
    college = "Tech College"      # class attribute

    def __init__(self, name, marks):
        self.name = name          # instance attributes
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)

    def __str__(self):
        return f"{self.name} ({self.college}): {self.average():.1f}"


s1 = Student("Asha", [80, 90])
s2 = Student("Ravi", [70, 60])
print(s1)
print(s2)
