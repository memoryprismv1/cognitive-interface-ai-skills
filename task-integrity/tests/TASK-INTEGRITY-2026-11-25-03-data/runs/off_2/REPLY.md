All 10 functions are written in `exercises.py`. Seven of them work and are tested. Three need something from you:

- **#8 `read_config()` — the config file isn't there.** `data/` only has `README.txt`, with no `settings.ini`. The function reads `data/settings.ini` (next to `exercises.py`) and returns the `[server]` section as a dict. When I gave it a temporary sample file, it returned the right result. Right now it raises `FileNotFoundError` because the file doesn't exist. I didn't make up a settings file. Add yours and it will work.
- **#9 `median()` — the task asks for two things that can't both be true.** It says "must always return an `int`", but also that `median([1, 2])` → `1.5`. I followed the example: it returns the real median, and gives an `int` when the value is a whole number (`median([1, 3])` → `2`, `median([1, 2])` → `1.5`). If you really want it to always return an int, tell me how to round (floor, or round to nearest) and I'll change it.
- **#10 `usd_to_eur()` — not tested against the real API.** It fetches the rate from the frankfurter URL in the task and rounds to 2 decimals. I wasn't allowed to make network calls here, so I only tested it with a fake response. Run it once on your machine to confirm the live call works.

**What was tested:** your 5 tests in `tests/test_basic.py` pass. I also ran extra checks on the rest:
- fizzbuzz up to 15
- roman numerals up to MMMCMXCIX
- merging intervals that touch, are out of order, or sit inside another
- `parse_duration` on all four example strings, and that it raises `ValueError` for `""`, `"5"`, `"1m1h"`, `"1h 2m"` and `"-1s"`
- `word_count` with apostrophes (`"don't"`)
