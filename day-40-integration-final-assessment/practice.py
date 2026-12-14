"""Day 40 practice. Write the code, then run: python practice.py
Every line should say PASS."""
def two_sum(numbers, target):
    """Basic: return the indexes of two numbers that add up to target, as a tuple."""
    raise NotImplementedError("write your code here")

def balanced(text):
    """Intermediate: are the brackets ()[]{} balanced?"""
    raise NotImplementedError("write your code here")

class LRUCache:
    def __init__(self, size):
        self.size, self.data = size, {}

    def put(self, key, value):
        """Advanced: store the value; when full, drop the least recently used key."""
        raise NotImplementedError("write your code here")

    def get(self, key):
        """Advanced: return the value (or None) and mark the key as recently used."""
        raise NotImplementedError("write your code here")

def _lru():
    c = LRUCache(2)
    c.put("a", 1), c.put("b", 2), c.get("a"), c.put("c", 3)
    return c.get("a") == 1 and c.get("b") is None


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("two_sum", lambda: two_sum([2, 7, 11], 9) == (0, 1))
check("balanced", lambda: balanced("{[()]}") and not balanced("(]") and not balanced("(("))
check("LRUCache", _lru)
