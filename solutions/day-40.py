"""Day 40 answers."""
def two_sum(numbers, target):
    """Basic: return the indexes of two numbers that add up to target, as a tuple."""
    seen = {}
    for i, n in enumerate(numbers):
        if target - n in seen:
            return seen[target - n], i
        seen[n] = i

def balanced(text):
    """Intermediate: are the brackets ()[]{} balanced?"""
    pairs, stack = {")": "(", "]": "[", "}": "{"}, []
    for ch in text:
        if ch in pairs.values():
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack

class LRUCache:
    def __init__(self, size):
        self.size, self.data = size, {}

    def put(self, key, value):
        """Advanced: store the value; when full, drop the least recently used key."""
        self.data.pop(key, None)
        self.data[key] = value
        if len(self.data) > self.size:
            del self.data[next(iter(self.data))]

    def get(self, key):
        """Advanced: return the value (or None) and mark the key as recently used."""
        if key not in self.data:
            return None
        self.data[key] = self.data.pop(key)
        return self.data[key]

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
