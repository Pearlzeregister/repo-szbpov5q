"""String manipulation utilities."""


def reverse(s):
    """Return the reversed string."""
    return s[::-1]


def is_palindrome(s):
    """Check if a string is a palindrome (case-insensitive, ignoring spaces)."""
    cleaned = s.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def capitalize_words(s):
    """Capitalize the first letter of each word."""
    return " ".join(word.capitalize() for word in s.split())


def count_vowels(s):
    """Count the number of vowels in a string."""
    return sum(1 for c in s.lower() if c in "aeiou")


def count_consonants(s):
    """Count the number of consonants in a string."""
    return sum(1 for c in s.lower() if c.isalpha() and c not in "aeiou")


def truncate(s, max_length, suffix="..."):
    """Truncate a string to a maximum length, adding a suffix if truncated."""
    if len(s) <= max_length:
        return s
    return s[: max_length - len(suffix)] + suffix


def remove_duplicates(s):
    """Remove duplicate characters from a string, preserving order."""
    seen = set()
    result = []
    for c in s:
        if c not in seen:
            seen.add(c)
            result.append(c)
    return "".join(result)


def caesar_cipher(text, shift):
    """Apply a Caesar cipher to the text with the given shift."""
    result = []
    for char in text:
        if char.isalpha():
            base = ord("A") if char.isupper() else ord("a")
            shifted = (ord(char) - base + shift) % 26 + base
            result.append(chr(shifted))
        else:
            result.append(char)
    return "".join(result)


def snake_to_camel(s):
    """Convert a snake_case string to camelCase."""
    parts = s.split("_")
    return parts[0] + "".join(word.capitalize() for word in parts[1:])


def camel_to_snake(s):
    """Convert a camelCase string to snake_case."""
    result = [s[0].lower()]
    for char in s[1:]:
        if char.isupper():
            result.append("_")
            result.append(char.lower())
        else:
            result.append(char)
    return "".join(result)
