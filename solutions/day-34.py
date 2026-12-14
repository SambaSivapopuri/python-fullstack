"""Day 34 answers."""
from itsdangerous import BadSignature, URLSafeTimedSerializer
from werkzeug.security import check_password_hash, generate_password_hash

signer = URLSafeTimedSerializer("practice-only")

def hash_password(password):
    """Basic: return a secure hash of the password."""
    return generate_password_hash(password)

def read_token(token):
    """Intermediate: return the data inside a token made by signer, or None if invalid or older than 1 hour."""
    try:
        return signer.loads(token, max_age=3600)
    except BadSignature:
        return None

def can(role, action):
    """Advanced: 'admin' may read, write, delete; 'student' may only read; others nothing."""
    return action in {"admin": {"read", "write", "delete"}, "student": {"read"}}.get(role, set())


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("hash_password", lambda: hash_password("abc") != "abc" and check_password_hash(hash_password("abc"), "abc"))
check("read_token", lambda: read_token(signer.dumps(7)) == 7 and read_token("junk") is None)
check("can", lambda: can("admin", "delete") and can("student", "read") and not can("student", "write") and not can("x", "read"))
