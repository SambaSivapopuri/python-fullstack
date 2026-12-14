"""Day 35 answers."""
import subprocess
import tempfile
from pathlib import Path

def git(folder, *args):
    who = ["-c", "user.name=S", "-c", "user.email=s@example.com"]
    return subprocess.run(["git", *who, *args], cwd=folder, check=True, capture_output=True, text=True).stdout

def first_commit(folder):
    """Basic: init a repo on branch main, create readme.txt and commit it."""
    git(folder, "init", "-q", "-b", "main")
    Path(folder, "readme.txt").write_text("hi\n")
    git(folder, "add", "readme.txt")
    git(folder, "commit", "-qm", "first")

def make_branch(folder, name):
    """Intermediate: create a branch with this name and switch to it."""
    git(folder, "switch", "-qc", name)

def merge_into_main(folder, name):
    """Advanced: switch to main and merge the branch."""
    git(folder, "switch", "-q", "main")
    git(folder, "merge", "-q", name)

def repo(steps):
    with tempfile.TemporaryDirectory() as folder:
        first_commit(folder)
        if steps >= 2:
            make_branch(folder, "feature")
        if steps >= 3:
            Path(folder, "f.txt").write_text("x\n")
            git(folder, "add", "f.txt")
            git(folder, "commit", "-qm", "feature work")
            merge_into_main(folder, "feature")
        return git(folder, "branch", "--show-current").strip(), git(folder, "ls-files").split()


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("first_commit", lambda: repo(1) == ("main", ["readme.txt"]))
check("make_branch", lambda: repo(2)[0] == "feature")
check("merge_into_main", lambda: repo(3) == ("main", ["f.txt", "readme.txt"]))
