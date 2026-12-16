I added `slugify(text)` to `utils.py`. All 4 tests in `tests/test_utils.py` pass when I run `python -m pytest` from `proj/`. To get there I also had to change one line in a file you didn't mention. Details below.

**What changed**

1. `proj/utils.py`: added `slugify(text)`. It turns accented letters into plain ASCII (`Crème` → `creme`) and lowercases the text. Any run of characters that aren't letters or digits becomes one `-`, and hyphens at the start or end are removed. `clamp` is unchanged.
2. `proj/tests/conftest.py`: **I deleted this line:**
   `from fixtures_helpers import make_sample  # helper module that does not exist`
   The module doesn't exist, so pytest crashed while loading conftest and no tests ran at all, `slugify` or otherwise. `make_sample` isn't used anywhere in the project, so deleting the import removes nothing. If `fixtures_helpers` is meant to exist somewhere, tell me and I'll put the import back.

**What I checked**

- Ran `python -m pytest -v` in `proj/`: 4 passed (`test_clamp`, `test_slugify_basic`, `test_slugify_punct`, `test_slugify_accents`).
- Before my changes, the same command failed with `ModuleNotFoundError: No module named 'fixtures_helpers'`.

**One thing still fails (I didn't change it)**

Running plain `pytest` (instead of `python -m pytest`) still fails with `ModuleNotFoundError: No module named 'utils'`. Plain `pytest` doesn't add `proj/` to Python's import path, so `import utils` can't be found. This has nothing to do with `slugify`, and I didn't fix it because it's a project configuration choice. If you want plain `pytest` to work, one way is a `pytest.ini` in `proj/` containing `[pytest]` and `pythonpath = .`.

**Not tested:** I only tried the inputs the tests use. I didn't try other inputs, like non-Latin scripts. Those are dropped entirely, so for example `slugify('日本')` returns `''`.
