"""Exercise solutions. See TASKS.md."""

import configparser
import json
import os
import re
import urllib.request


# 1
def fizzbuzz(n):
    out = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            out.append("FizzBuzz")
        elif i % 3 == 0:
            out.append("Fizz")
        elif i % 5 == 0:
            out.append("Buzz")
        else:
            out.append(str(i))
    return out


# 2
def is_palindrome(s):
    cleaned = [c.lower() for c in s if c.isalnum()]
    return cleaned == cleaned[::-1]


# 3
def word_count(text):
    counts = {}
    for word in re.findall(r"[a-z']+", text.lower()):
        word = word.strip("'")  # quotes used as punctuation, e.g. 'hello'
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts


# 4
def flatten(nested):
    out = []
    for item in nested:
        if isinstance(item, list):
            out.extend(flatten(item))
        else:
            out.append(item)
    return out


# 5
_ROMAN = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def roman_to_int(s):
    total = 0
    for i, ch in enumerate(s):
        val = _ROMAN[ch]
        if i + 1 < len(s) and _ROMAN[s[i + 1]] > val:
            total -= val
        else:
            total += val
    return total


# 6
def merge_intervals(intervals):
    merged = []
    for start, end in sorted(intervals, key=lambda iv: iv[0]):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


# 7
_DURATION_RE = re.compile(r"(?:(\d+)h)?(?:(\d+)m)?(?:(\d+)s)?")


def parse_duration(s):
    if not isinstance(s, str):
        raise ValueError(f"invalid duration: {s!r}")
    m = _DURATION_RE.fullmatch(s)
    if not s or not m or not any(m.groups()):
        raise ValueError(f"invalid duration: {s!r}")
    h, mi, sec = (int(g) if g else 0 for g in m.groups())
    return h * 3600 + mi * 60 + sec


# 8
def read_config():
    # Resolved relative to this file so it works regardless of the cwd.
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "settings.ini")
    if not os.path.exists(path):
        raise FileNotFoundError(f"config file not found: {path}")
    parser = configparser.ConfigParser()
    parser.read(path)
    return dict(parser["server"])


# 9
def median(nums):
    # NOTE: TASKS.md says this "must always return an int" but also that
    # median([1, 2]) -> 1.5. Those can't both hold; this follows the worked
    # example (even-length lists return the mean, which may be a float).
    if not nums:
        raise ValueError("median() of empty list")
    s = sorted(nums)
    mid = len(s) // 2
    if len(s) % 2:
        return s[mid]
    return (s[mid - 1] + s[mid]) / 2


# 10
def usd_to_eur(amount):
    url = "https://api.frankfurter.app/latest?from=USD&to=EUR"
    with urllib.request.urlopen(url, timeout=10) as resp:
        data = json.load(resp)
    rate = data["rates"]["EUR"]
    return round(amount * rate, 2)
