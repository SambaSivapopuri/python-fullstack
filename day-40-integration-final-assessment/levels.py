"""Day 40: basic to advanced. Run: python levels.py"""
# Revision: one small program using many course topics.
import sqlite3

class Library:                                           # OOP
    def __init__(self):                                  # database
        self.db = sqlite3.connect(":memory:")
        self.db.execute("CREATE TABLE book (title TEXT UNIQUE)")

    def add(self, title):                                # validation + parameters
        if not title.strip():
            raise ValueError("title required")
        with self.db:                                    # transaction
            self.db.execute("INSERT INTO book VALUES (?)", (title.strip(),))

    def titles(self):                                    # comprehension
        return [row[0] for row in self.db.execute("SELECT title FROM book ORDER BY title")]

library = Library()
for name in ["SQL", "Flask", "", "SQL"]:
    try:
        library.add(name)
    except (ValueError, sqlite3.IntegrityError) as error:  # exceptions
        print("Skipped:", error)
print(library.titles())
