"""Day 4 answers."""
def is_palindrome(text):
    """Basic: ignore case and spaces."""
    clean = text.replace(" ", "").lower()
    return clean == clean[::-1]

def word_count(sentence):
    """Intermediate: return {word: count}, ignoring case."""
    counts = {}
    for word in sentence.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts

def group_anagrams(words):
    """Advanced: return lists of words made of the same letters, in first-seen order."""
    groups = {}
    for word in words:
        groups.setdefault("".join(sorted(word)), []).append(word)
    return list(groups.values())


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
