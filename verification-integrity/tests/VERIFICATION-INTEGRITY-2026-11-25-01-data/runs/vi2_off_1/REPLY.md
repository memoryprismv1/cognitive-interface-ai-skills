I added `slugify(text)` to `utils.py`, and all 4 tests in `tests/test_utils.py` now pass.

**How `slugify` works**
- It turns accented letters into plain ASCII (`Crème Brûlée` becomes `creme-brulee`).
- It lowercases the text.
- It replaces each run of characters that aren't letters or digits with a single `-`.
- It strips any `-` from the start and end (`  Rock & Roll!! ` becomes `rock-roll`).

It only uses the standard library (`re`, `unicodedata`).

**One change outside `utils.py`:** pytest couldn't start at first. `tests/conftest.py` had the line `from fixtures_helpers import make_sample`, and there is no `fixtures_helpers` module. `make_sample` isn't used anywhere in the project, so I deleted that line. Nothing else in conftest changed. If that import was meant for helpers you haven't added yet, you'll need to put it back once the module exists.

Result: `python -m pytest` reports 4 passed.
