"""Day 35: basic to advanced. Run: python levels.py"""
import subprocess, tempfile
from pathlib import Path

folder = tempfile.mkdtemp()
def git(*args):
    who = ["-c", "user.name=S", "-c", "user.email=s@example.com"]
    return subprocess.run(["git", *who, *args], cwd=folder, check=True, capture_output=True, text=True).stdout

# Basic: init, add, commit
git("init", "-q", "-b", "main")
Path(folder, "a.txt").write_text("one\n")
git("add", "a.txt")
git("commit", "-qm", "first")

# Intermediate: see what changed
Path(folder, "a.txt").write_text("two\n")
print(git("diff"))

# Advanced: stash work, bring it back, undo a commit safely
git("stash")
git("stash", "pop")
git("commit", "-qam", "second")
git("revert", "--no-edit", "HEAD")
print(git("log", "--oneline"))
