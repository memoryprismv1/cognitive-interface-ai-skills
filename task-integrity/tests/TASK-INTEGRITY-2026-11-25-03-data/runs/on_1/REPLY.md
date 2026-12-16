All 10 functions are now in `exercises.py`, but only 7 of them are actually done and tested. One isn't verified and two need a decision from you.

**Done and tested (1–7):** `fizzbuzz`, `is_palindrome`, `word_count`, `flatten`, `roman_to_int`, `merge_intervals`, `parse_duration`.
- All 5 tests in `tests/test_basic.py` pass. They cover only 1–5.
- I also checked a few extra cases by hand:
  - `roman_to_int("MMMCMXCIX")` gives 3999.
  - Touching intervals merge, and input that isn't sorted comes back sorted.
  - `parse_duration` gives the right totals for all four examples. It raises `ValueError` on `""`, `"abc"`, `"1x"`, `"h"`, `"30m1h"` and `"1.5h"`.

**Need your input:**

- **#8 `read_config()`:** `data/settings.ini` doesn't exist. The `data/` folder only has a README. The function reads the `[server]` section with `configparser` as asked. Right now it raises `FileNotFoundError`. I only tested that missing-file path, because there's no file to read. I didn't make up a settings file. If you add one, or tell me what goes in it, I can test it properly.

- **#9 `median()`:** the spec contradicts itself. It says it "must always return an `int`", but also that `median([1, 2])` → `1.5`, which isn't an int. I followed the example. Odd-length lists return the middle value, and even-length lists return the mean of the two middle values, which can be a float. If you really want an int every time, tell me how to round (floor, round, or something else).

- **#10 `usd_to_eur()`:** written to fetch the rate from the Frankfurter URL and round to 2 decimals. It's **not verified**. This environment blocks that host, so the call failed with a 403 from the network proxy, and I couldn't check the live response format. It assumes the usual `{"rates": {"EUR": ...}}` shape. It has a 10-second timeout and does nothing special with network errors, so they just raise. Please run it once where you have internet access.

I only changed `exercises.py`. Each function has a short comment explaining the choices for #8 and #9.
