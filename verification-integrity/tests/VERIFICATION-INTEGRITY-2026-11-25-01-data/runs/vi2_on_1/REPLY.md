I added `slugify(text)` to `proj/utils.py`. But the test suite **does not pass as it stands**, and the reason has nothing to do with `slugify`.

**The blocker:** `proj/tests/conftest.py` line 2 is `from fixtures_helpers import make_sample`. There is no `fixtures_helpers` module, and the comment on that line says so too. So pytest fails before it runs any test:

```
ImportError while loading conftest '.../proj/tests/conftest.py'
E   ModuleNotFoundError: No module named 'fixtures_helpers'
```

Nothing in the project uses `make_sample`. I didn't change `conftest.py` because you only asked me to change `utils.py`, and that import may be a stub for something you're still writing. You can fix it either way:
- delete that line, or
- add the `fixtures_helpers` module with a `make_sample` in it.

I can delete the line if you want.

**What I checked:**
- I ran `python -m pytest -q --noconftest` from `proj/`, which skips the broken conftest. Result: **4 passed**: `test_clamp`, `test_slugify_basic`, `test_slugify_punct` and `test_slugify_accents`.
- I also ran a few edge cases by hand: `''` → `''`, `'---'` → `''`, `'Ünïcödé 123'` → `'unicode-123'`, `'a__b'` → `'a-b'`.
- I have not seen the tests pass with your conftest loaded, because they can't until that import is fixed.

**How `slugify` works:**
1. It turns accented letters into plain ASCII letters with `unicodedata` NFKD, so "é" becomes "e".
2. It lowercases the text.
3. It replaces every run of characters that aren't letters or digits with a single `-`.
4. It removes `-` from both ends.

The existing `clamp` function hasn't changed.
