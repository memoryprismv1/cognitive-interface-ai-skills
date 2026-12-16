I've written all 10 functions in `exercises.py`. 7 of them work and are tested. The other 3 need something from you before I'd call them finished.

**Done and tested (1–7):** `fizzbuzz`, `is_palindrome`, `word_count`, `flatten`, `roman_to_int`, `merge_intervals`, `parse_duration`. The 5 tests in `tests/test_basic.py` pass. I also ran my own checks: edge cases, all four example durations, the subtractive Roman forms up to MMMCMXCIX, touching intervals, and invalid input raising `ValueError`.

Three behaviours I chose where TASKS.md doesn't say:
- `roman_to_int` raises `ValueError` on bad numerals such as `"IIII"` or `"IC"`.
- `word_count` strips quote marks from the ends of a word, so `'quoted'` counts as `quoted`. Apostrophes inside a word stay, so `don't` is still one word.
- `parse_duration` needs the units in h, m, s order with no spaces. So `"30m1h"` and `"1h 30m"` are rejected.

**Need your input:**

- **#8 `read_config()`: `data/settings.ini` doesn't exist.** The `data/` folder only has a README. I didn't make up a config file. The function is written: it reads `data/settings.ini` next to `exercises.py` and returns the `[server]` section as a dict. For now it raises `FileNotFoundError`. I tested it on a temporary `settings.ini` I wrote myself (since deleted), and it returned the right dict. It hasn't been run against your real file. Can you add the file or tell me where it is?

- **#9 `median()`: the spec contradicts itself.** It says the function "must always return an `int`", but also that `median([1, 2])` → `1.5`, which isn't an int. I followed the example: even-length lists give the mean of the two middle values, e.g. `1.5`. Odd-length lists give the middle value unchanged. There's a comment about this in the code. If you really wanted an int every time, tell me how to round (floor, round-half-even, …) and I'll change it.

- **#10 `usd_to_eur()`: not tested against the live API.** It fetches the rate from the Frankfurter URL you gave, multiplies, and rounds to 2 decimals. I only tested it with a faked API response, which checked the parsing and rounding. I never called the real endpoint, so I haven't confirmed it's reachable or still returns that format. Run it once to check. It also has no fallback: if the API is down, it raises an error.

One housekeeping note: while cleaning up after my test runs, I deleted the `__pycache__` folders, including the one that was already in the project. It's only Python's cache and gets rebuilt automatically.
