"""Day 37: basic to advanced. Run: python levels.py"""
import os
from dataclasses import dataclass

# Basic: read a setting with a default
print(os.environ.get("APP_NAME", "School"))

# Intermediate: text must be converted
os.environ["PORT"] = "8000"
print(int(os.environ["PORT"]) + 1)

# Advanced: one validated settings object
@dataclass(frozen=True)
class Settings:
    port: int
    debug: bool

    @classmethod
    def load(cls, env):
        return cls(int(env.get("PORT", 5000)), env.get("DEBUG", "false").lower() == "true")

print(Settings.load(os.environ))
