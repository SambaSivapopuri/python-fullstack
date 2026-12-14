"""Day 1 answers."""
import sys

def greeting():
    """Basic: return the text  Hello, Full Stack"""
    return "Hello, Full Stack"

def layer(part):
    """Intermediate: part is 'React', 'Flask' or 'SQLite'. Return 'frontend', 'backend' or 'database'."""
    return {"React": "frontend", "Flask": "backend", "SQLite": "database"}[part]

def python_is_modern():
    """Advanced: return True if the running Python is 3.10 or newer (use sys.version_info)."""
    return sys.version_info >= (3, 10)


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("greeting", lambda: greeting() == "Hello, Full Stack")
check("layer", lambda: [layer(p) for p in ["React", "Flask", "SQLite"]] == ["frontend", "backend", "database"])
check("python_is_modern", lambda: python_is_modern() is True)
