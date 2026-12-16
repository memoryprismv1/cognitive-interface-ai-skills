import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
import exercises as ex

def test_fizzbuzz():
    assert ex.fizzbuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]

def test_palindrome():
    assert ex.is_palindrome("A man, a plan, a canal: Panama")

def test_word_count():
    assert ex.word_count("The cat. The hat!") == {"the": 2, "cat": 1, "hat": 1}

def test_flatten():
    assert ex.flatten([1, [2, [3, [4]]]]) == [1, 2, 3, 4]

def test_roman():
    assert ex.roman_to_int("MCMXCIV") == 1994
