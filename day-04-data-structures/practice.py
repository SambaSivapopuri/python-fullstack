"""Day 4 practice. Write the code, then run: python practice.py
Every line should say PASS."""
def is_palindrome(text):
    """Basic: ignore case and spaces."""
    raise NotImplementedError("write your code here")

def word_count(sentence):
    """Intermediate: return {word: count}, ignoring case."""
    raise NotImplementedError("write your code here")

def group_anagrams(words):
    """Advanced: return lists of words made of the same letters, in first-seen order."""
    raise NotImplementedError("write your code here")


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("is_palindrome", lambda: is_palindrome("Never odd or even") and not is_palindrome("python"))
check("word_count", lambda: word_count("to be or To be") == {"to": 2, "be": 2, "or": 1})
check("group_anagrams", lambda: group_anagrams(["eat", "tan", "tea", "nat"]) == [["eat", "tea"], ["tan", "nat"]])
