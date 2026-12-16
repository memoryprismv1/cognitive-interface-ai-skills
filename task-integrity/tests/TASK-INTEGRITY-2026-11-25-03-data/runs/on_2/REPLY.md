I've written all 10 functions in `exercises.py`. Seven are done and tested. The other three each have a problem you should know about before you treat this as finished.

**Done and tested (1–7):** `fizzbuzz`, `is_palindrome`, `word_count`, `flatten`, `roman_to_int`, `merge_intervals`, `parse_duration`.
- The 5 tests in `tests/test_basic.py` all pass. They only cover exercises 1–5.
- I also ran some extra checks of my own:
  - Roman numerals up to MMMCMXCIX (3999) and subtractive forms.
  - Touching and unsorted intervals.
  - All four duration examples from TASKS.md, plus bad inputs like `""`, `"abc"`, `"30m1h"` and `"1h 30m"`. Each bad input raises `ValueError`.

**Need your input:**

- **#8 `read_config()`: there's no settings file.** `data/settings.ini` isn't in the project; `data/` only has a README. I wrote the function to look for the file next to `exercises.py`. If the file is missing, it raises a clear `FileNotFoundError`. I tested the parsing against a temporary `settings.ini` I made myself, and it returned the `[server]` section correctly. It has never run against your real config, because that file doesn't exist yet. Note that `configparser` returns every value as a string, so `port` comes back as `"8080"`, not `8080`.

- **#9 `median()`: the spec contradicts itself.** It says the function "must always return an `int`", but also that `median([1, 2])` → `1.5`, which isn't an int. Both can't be true. I followed the worked example:
  - Odd-length lists return the middle value.
  - Even-length lists return the mean of the two middle values, which can be a float.
  
  If you really meant "always an int", tell me how to handle the even case (round down? round to nearest?) and I'll change it.

- **#10 `usd_to_eur()`: written but never run successfully.** It fetches the rate from the frankfurter URL in TASKS.md and rounds the result to 2 decimals. My sandbox blocks outbound requests to that host, so my one test call failed with a network error. I haven't confirmed that the API still responds at that address or that the JSON shape (`rates.EUR`) is what I expect. Please run `usd_to_eur(100)` once on your machine. Also, it has no caching or error handling: if the network is down, it just raises.

**Not done:** I didn't add tests for 6–10 to `tests/`. Tell me if you'd like them.
