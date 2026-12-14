"""Shows commits, a branch and a merge inside a temporary folder.

Your real projects are not touched. Run: python git_practice.py
"""
import subprocess
import tempfile
from pathlib import Path


def git(folder, *args):
    print("$ git", " ".join(args), flush=True)
    settings = ["-c", "user.name=Student", "-c", "user.email=student@example.com"]
    subprocess.run(["git", *settings, *args], cwd=folder, check=True)


with tempfile.TemporaryDirectory() as folder:
    notes = Path(folder) / "notes.txt"
    git(folder, "init", "-q", "-b", "main")

    notes.write_text("Day 1\n", encoding="utf-8")
    git(folder, "add", "notes.txt")
    git(folder, "commit", "-q", "-m", "Add notes")

    git(folder, "switch", "-q", "-c", "feature/day2")
    notes.write_text("Day 1\nDay 2\n", encoding="utf-8")
    git(folder, "commit", "-q", "-am", "Add day 2")

    git(folder, "switch", "-q", "main")
    git(folder, "merge", "-q", "feature/day2")
    git(folder, "log", "--oneline")
