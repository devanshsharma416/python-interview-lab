"""02: Strings. Python built-ins (split, join, slicing, Counter) ka sahi use."""

from collections import Counter


def reverse_words(s):
    """Q: Words ka order ulta karo; extra spaces hatao.
    Example: reverse_words("  the sky  is blue ") -> "blue is sky the"
    """
    return " ".join(reversed(s.split()))


def is_palindrome(s):
    """Q: Sirf letters/digits dekho, case ignore karo. Palindrome hai?
    Example: is_palindrome("A man, a plan, a canal: Panama") -> True
    """
    # O(n) two pointers bhi; yahan clean version
    cleaned = [c.lower() for c in s if c.isalnum()]
    return cleaned == cleaned[::-1]


def first_unique_char(s):
    """Q: Pehle non-repeating character ka index, nahi hai to -1.
    Example: first_unique_char("leetcode") -> 0, first_unique_char("aabb") -> -1
    """
    counts = Counter(s)
    for i, c in enumerate(s):
        if counts[c] == 1:
            return i
    return -1


def compress(s):
    """Q: Run-length encoding: "aaabcc" -> "a3b1c2". Khaali string -> "".
    Example: compress("aaabcc") -> "a3b1c2"
    """
    if not s:
        return ""
    out = []
    prev, count = s[0], 1
    for c in s[1:]:
        if c == prev:
            count += 1
        else:
            out.append(f"{prev}{count}")
            prev, count = c, 1
    out.append(f"{prev}{count}")
    return "".join(out)


def longest_common_prefix(words):
    """Q: Sab words ka sabse lamba common prefix.
    Example: longest_common_prefix(["flower", "flow", "flight"]) -> "fl"
    """
    if not words:
        return ""
    # zip(*words) column-by-column chalta hai, sabse chhote word pe ruk jaata hai
    prefix = []
    for chars in zip(*words):
        if len(set(chars)) != 1:
            break
        prefix.append(chars[0])
    return "".join(prefix)


def roman_to_int(s):
    """Q: Roman numeral ko integer mein. Chhota symbol bade se pehle ho to minus (IV = 4).
    Example: roman_to_int("MCMXCIV") -> 1994
    """
    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    for i, c in enumerate(s):
        if i + 1 < len(s) and values[c] < values[s[i + 1]]:
            total -= values[c]
        else:
            total += values[c]
    return total


def is_rotation(a, b):
    """Q: Kya b, a ka rotation hai?
    Example: is_rotation("waterbottle", "erbottlewat") -> True
    """
    # Trick: a+a mein a ke saare rotations hote hain
    return len(a) == len(b) and b in a + a


def count_vowels_consonants(s):
    """Q: (vowels, consonants) count lautao; sirf letters gino, case ignore.
    Example: count_vowels_consonants("Hello World!") -> (3, 7)
    """
    letters = [c.lower() for c in s if c.isalpha()]
    vowels = sum(c in "aeiou" for c in letters)
    return vowels, len(letters) - vowels


def capitalize_words(s):
    """Q: Har word ka pehla letter capital, baaki same (single spaces).
    Example: capitalize_words("hello python world") -> "Hello Python World"
    """
    # .title() "it's" ko "It'S" bana deta hai, isliye manual
    return " ".join(w[:1].upper() + w[1:] for w in s.split(" "))


# ------------------------------ tests ------------------------------
def test_reverse_words():
    assert reverse_words("  the sky  is blue ") == "blue is sky the"
    assert reverse_words("one") == "one"

def test_is_palindrome():
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert not is_palindrome("race a car")
    assert is_palindrome("")

def test_first_unique_char():
    assert first_unique_char("leetcode") == 0
    assert first_unique_char("loveleetcode") == 2
    assert first_unique_char("aabb") == -1

def test_compress():
    assert compress("aaabcc") == "a3b1c2"
    assert compress("a") == "a1"
    assert compress("") == ""

def test_longest_common_prefix():
    assert longest_common_prefix(["flower", "flow", "flight"]) == "fl"
    assert longest_common_prefix(["dog", "racecar", "car"]) == ""
    assert longest_common_prefix(["same"]) == "same"

def test_roman_to_int():
    assert roman_to_int("III") == 3
    assert roman_to_int("LVIII") == 58
    assert roman_to_int("MCMXCIV") == 1994

def test_is_rotation():
    assert is_rotation("waterbottle", "erbottlewat")
    assert not is_rotation("abc", "acb")
    assert not is_rotation("abc", "abcd")

def test_count_vowels_consonants():
    assert count_vowels_consonants("Hello World!") == (3, 7)
    assert count_vowels_consonants("123") == (0, 0)

def test_capitalize_words():
    assert capitalize_words("hello python world") == "Hello Python World"
    assert capitalize_words("it's ok") == "It's Ok"
