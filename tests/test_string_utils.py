"""Tests for the string_utils module."""

from src.string_utils import (
    reverse,
    is_palindrome,
    capitalize_words,
    count_vowels,
    count_consonants,
    truncate,
    remove_duplicates,
    caesar_cipher,
    snake_to_camel,
    camel_to_snake,
)


def test_reverse():
    assert reverse("hello") == "olleh"
    assert reverse("") == ""
    assert reverse("a") == "a"


def test_is_palindrome():
    assert is_palindrome("racecar") is True
    assert is_palindrome("hello") is False
    assert is_palindrome("A man a plan a canal Panama") is True


def test_capitalize_words():
    assert capitalize_words("hello world") == "Hello World"
    assert capitalize_words("already Capital") == "Already Capital"
    assert capitalize_words("") == ""


def test_count_vowels():
    assert count_vowels("hello") == 2
    assert count_vowels("AEIOU") == 5
    assert count_vowels("xyz") == 0


def test_count_consonants():
    assert count_consonants("hello") == 3
    assert count_consonants("aeiou") == 0
    assert count_consonants("bcdfg") == 5


def test_truncate():
    assert truncate("hello world", 20) == "hello world"
    assert truncate("hello world", 8) == "hello..."
    assert truncate("hello world", 5, "~") == "hell~"


def test_remove_duplicates():
    assert remove_duplicates("aabbcc") == "abc"
    assert remove_duplicates("hello") == "helo"
    assert remove_duplicates("") == ""


def test_caesar_cipher():
    assert caesar_cipher("abc", 1) == "bcd"
    assert caesar_cipher("xyz", 3) == "abc"
    assert caesar_cipher("ABC", 1) == "BCD"
    assert caesar_cipher("hello!", 0) == "hello!"
    assert caesar_cipher("a1b2", 1) == "b1c2"


def test_snake_to_camel():
    assert snake_to_camel("hello_world") == "helloWorld"
    assert snake_to_camel("one_two_three") == "oneTwoThree"
    assert snake_to_camel("single") == "single"


def test_camel_to_snake():
    assert camel_to_snake("helloWorld") == "hello_world"
    assert camel_to_snake("oneTwoThree") == "one_two_three"
    assert camel_to_snake("single") == "single"
