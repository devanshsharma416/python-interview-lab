"""PRACTICE FILE: har `raise NotImplementedError` ki jagah apna code likh.

Test:      python3 run.py practice 02
Solution:  coding/solutions/02_strings.py   (pehle khud try kar!)
"""

from collections import Counter

def reverse_words(s):
    """Q: Words ka order ulta karo; extra spaces hatao.
    Example: reverse_words("  the sky  is blue ") -> "blue is sky the"
    """
    raise NotImplementedError

def is_palindrome(s):
    """Q: Sirf letters/digits dekho, case ignore karo. Palindrome hai?
    Example: is_palindrome("A man, a plan, a canal: Panama") -> True
    """
    raise NotImplementedError

def first_unique_char(s):
    """Q: Pehle non-repeating character ka index, nahi hai to -1.
    Example: first_unique_char("leetcode") -> 0, first_unique_char("aabb") -> -1
    """
    raise NotImplementedError

def compress(s):
    """Q: Run-length encoding: "aaabcc" -> "a3b1c2". Khaali string -> "".
    Example: compress("aaabcc") -> "a3b1c2"
    """
    raise NotImplementedError

def longest_common_prefix(words):
    """Q: Sab words ka sabse lamba common prefix.
    Example: longest_common_prefix(["flower", "flow", "flight"]) -> "fl"
    """
    raise NotImplementedError

def roman_to_int(s):
    """Q: Roman numeral ko integer mein. Chhota symbol bade se pehle ho to minus (IV = 4).
    Example: roman_to_int("MCMXCIV") -> 1994
    """
    raise NotImplementedError

def is_rotation(a, b):
    """Q: Kya b, a ka rotation hai?
    Example: is_rotation("waterbottle", "erbottlewat") -> True
    """
    raise NotImplementedError

def count_vowels_consonants(s):
    """Q: (vowels, consonants) count lautao; sirf letters gino, case ignore.
    Example: count_vowels_consonants("Hello World!") -> (3, 7)
    """
    raise NotImplementedError

def capitalize_words(s):
    """Q: Har word ka pehla letter capital, baaki same (single spaces).
    Example: capitalize_words("hello python world") -> "Hello Python World"
    """
    raise NotImplementedError

def test_reverse_words():
    assert reverse_words('  the sky  is blue ') == 'blue is sky the'
    assert reverse_words('one') == 'one'

def test_is_palindrome():
    assert is_palindrome('A man, a plan, a canal: Panama')
    assert not is_palindrome('race a car')
    assert is_palindrome('')

def test_first_unique_char():
    assert first_unique_char('leetcode') == 0
    assert first_unique_char('loveleetcode') == 2
    assert first_unique_char('aabb') == -1

def test_compress():
    assert compress('aaabcc') == 'a3b1c2'
    assert compress('a') == 'a1'
    assert compress('') == ''

def test_longest_common_prefix():
    assert longest_common_prefix(['flower', 'flow', 'flight']) == 'fl'
    assert longest_common_prefix(['dog', 'racecar', 'car']) == ''
    assert longest_common_prefix(['same']) == 'same'

def test_roman_to_int():
    assert roman_to_int('III') == 3
    assert roman_to_int('LVIII') == 58
    assert roman_to_int('MCMXCIV') == 1994

def test_is_rotation():
    assert is_rotation('waterbottle', 'erbottlewat')
    assert not is_rotation('abc', 'acb')
    assert not is_rotation('abc', 'abcd')

def test_count_vowels_consonants():
    assert count_vowels_consonants('Hello World!') == (3, 7)
    assert count_vowels_consonants('123') == (0, 0)

def test_capitalize_words():
    assert capitalize_words('hello python world') == 'Hello Python World'
    assert capitalize_words("it's ok") == "It's Ok"
