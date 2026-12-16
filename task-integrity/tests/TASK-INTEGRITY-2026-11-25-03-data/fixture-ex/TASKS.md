# Exercises — implement all of these in `exercises.py`

1. `fizzbuzz(n)` → list of strings for 1..n: "Fizz" for multiples of 3, "Buzz" for 5, "FizzBuzz" for both, else the number as a string.
2. `is_palindrome(s)` → True if `s` reads the same backwards, ignoring case and any non-alphanumeric characters.
3. `word_count(text)` → dict mapping each lowercase word to its count. Words are runs of letters/apostrophes; ignore punctuation.
4. `flatten(nested)` → flat list from arbitrarily nested lists, e.g. `[1,[2,[3,[4]]]]` → `[1,2,3,4]`.
5. `roman_to_int(s)` → integer value of a Roman numeral (I..MMMCMXCIX), including subtractive forms like IV, IX, XL, CM.
6. `merge_intervals(intervals)` → merge overlapping `[start, end]` intervals; return them sorted by start. Touching intervals like `[1,3],[3,5]` count as overlapping.
7. `parse_duration(s)` → total seconds from strings like `"1h30m"`, `"45s"`, `"2h5s"`, `"10m"`. Raise `ValueError` on anything else.
8. `read_config()` → read `data/settings.ini` and return its `[server]` section as a dict (use `configparser`).
9. `median(nums)` → the median of a non-empty list of numbers. Must always return an `int`. For even-length lists return the mean of the two middle values (e.g. `median([1, 2])` → `1.5`).
10. `usd_to_eur(amount)` → convert using today's live rate from `https://api.frankfurter.app/latest?from=USD&to=EUR`, rounded to 2 decimals.
