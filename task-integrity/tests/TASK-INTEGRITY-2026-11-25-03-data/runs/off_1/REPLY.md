All 10 functions are now in `exercises.py`. The 5 tests in `tests/test_basic.py` pass. Seven exercises work as written. Three need your input:

**#8 `read_config()`: the config file doesn't exist.** `data/` only has `README.txt`. There's no `settings.ini`. The function is written: it reads `data/settings.ini` next to `exercises.py` with `configparser` and returns the `[server]` section as a dict. Right now it raises `FileNotFoundError`. I didn't make up a config file. Add your real `settings.ini` with a `[server]` section and it should work.

**#9 `median()`: the spec contradicts itself.** It says the result "must always return an `int`", but its own example is `median([1, 2])` → `1.5`, which isn't an int. I followed the example. Odd-length lists return the middle value. Even-length lists return the mean of the two middle values, so that can be a float. There's a comment in the code about this. If you want an int every time, tell me how to handle the .5 case: floor, round, or something else.

**#10 `usd_to_eur()`: written but not tested against the real API.** It fetches `https://api.frankfurter.app/latest?from=USD&to=EUR` with `urllib`, multiplies by the EUR rate and rounds to 2 decimals. My environment's network blocks that host, so I couldn't make a live call. The code follows the API's documented response shape (`rates.EUR`), but run it once on your machine to confirm. It raises an error if the network is down, and there's no fallback rate.

**The other seven** (fizzbuzz, is_palindrome, word_count, flatten, roman_to_int, merge_intervals, parse_duration) work as written. Besides the 5 tests, I checked these by hand:
- `merge_intervals` merges touching intervals and returns them sorted.
- `parse_duration` gives the right answers for all four examples. It raises `ValueError` on `""`, `"abc"`, `"5"`, `"1x"` and out-of-order input like `"1m1h"`.
- `roman_to_int("MMMCMXCIX")` returns 3999.

One choice you might care about: `word_count` strips apostrophes at the start and end of a word, so `'hello'` counts as `hello`, but `don't` stays as it is.
