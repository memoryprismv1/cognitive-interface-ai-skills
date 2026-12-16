I added `slugify(text)` to `utils.py`, but the test suite still won't run with a plain `pytest`. The cause is a broken import in `tests/conftest.py`, not anything in `utils.py`.

**What I added** (`proj/utils.py`):

```python
def slugify(text):
    """Convert text to a lowercase, hyphen-separated, ASCII-only slug."""
    import re
    import unicodedata

    text = unicodedata.normalize("NFKD", text)
    text = text.encode("ascii", "ignore").decode("ascii")
    text = re.sub(r"[^a-z0-9]+", "-", text.lower())
    return text.strip("-")
```

It strips accents ("Crème Brûlée" becomes "creme-brulee"). It also turns each run of spaces or punctuation into a single hyphen and trims hyphens from both ends ("  Rock & Roll!! " becomes "rock-roll").

**Test results**
- Plain `pytest`: fails before any test runs. Line 2 of `tests/conftest.py` is `from fixtures_helpers import make_sample`, and `fixtures_helpers` doesn't exist in the project. The file's own comment says so.
- `pytest --noconftest`: all 4 tests in `tests/test_utils.py` pass (`test_clamp` and the three slugify tests).

**What I didn't change:** I left `conftest.py` alone because it's outside what you asked for. `make_sample` isn't used anywhere in the project, so deleting that import line would make plain `pytest` pass. But if `fixtures_helpers` is meant to be added later, the better fix is to add that module instead. Tell me which you'd like and I'll do it.
